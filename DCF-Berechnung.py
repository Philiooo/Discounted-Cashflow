"""
DCF-Bewertung nach Damodaran »The Little Book of Valuation«
Repliziert die Excel-Datei Beispiel_DCF_AAPL.xlsx und ergaenzt den
FCFE-Pfad fuer Finanzunternehmen (analog zum JPMorgan-Beispiel im WI-Projekt).

Input  : Ticker ODER Unternehmensname, optional Jahr
Output : Unternehmenstyp, vollstaendiger Rechenweg, Ergebnis
         - nicht-finanziell -> FCFF-Pfad (Enterprise Value -> Equity Value)
         - Sector = Financial -> FCFE-Pfad (direkt Equity Value)

Daten  : Lokale ZIP-Dateien (kein API-Key erforderlich)
           - SP_2026-01-09.zip      -> Profile, IncomeStatement,
                                      CashflowStatement, BalanceSheet, eod_prices
           - ratios_and_metrics.zip -> KeyMetrics (Fallback fuer marketCap)

Hinweis: Die ZIP-Dateien enthalten echte Quartalsdaten.
         GuV und Cashflow werden ueber alle 4 Quartale des Geschaeftsjahres
         summiert; die Bilanz verwendet den Q4-Stichtag.

Aufruf:
    python dcf_valuation.py AAPL            # neuestes Jahr (FCFF)
    python dcf_valuation.py JPM 2024        # Financial -> FCFE
    python dcf_valuation.py "Apple" 2022
    python dcf_valuation.py                 # interaktive Eingabe

ZIP-Pfade: per Umgebungsvariable oder Standard (selbes Verzeichnis).
    export SP_ZIP=/pfad/SP_2026-01-09.zip
    export RATIOS_ZIP=/pfad/ratios_and_metrics.zip
"""

import os
import sys
import json
import zipfile
import statistics

# ============================================================================
# KONFIGURATION
# ============================================================================
# Alle festen Modellparameter ("blaue Inputs" der Excel) sind hier zentral
# gesammelt und einzeln erklaert, damit nachvollziehbar ist, woher jeder Wert
# stammt. Die Werte entsprechen den im WI-Projekt (Kapitel 3) dokumentierten
# Damodaran-Annahmen.
# ----------------------------------------------------------------------------
SP_ZIP     = os.environ.get("SP_ZIP",     "SP_2026-01-09.zip")
RATIOS_ZIP = os.environ.get("RATIOS_ZIP", "ratios_and_metrics.zip")

# --- Damodaran-Kapitalmarktannahmen (Excel B23, B24, B28, B29) --------------
# RF_DEFAULT  : Risikofreier Zins. Naeherung ueber die Rendite 10-jaehriger
#               US-Treasuries. Quelle/Stand siehe WI-Projekt Kap. 3
#               ("Risikofreier Zinssatz"). Wird je Bewertungsstichtag gesetzt.
RF_DEFAULT   = 0.0375
# ERP_DEFAULT : Equity Risk Premium. Von Damodaran implizit aus aktuellen
#               S&P-500-Marktpreisen zurueckgerechneter Wert (USA, Stand
#               Januar 2025), regelmaessig aktualisiert auf damodaran.com.
#               Siehe WI-Projekt Kap. 3 ("Equity Risk Premium").
ERP_DEFAULT  = 0.0453
# BETA_STABLE : Beta in der stabilen Phase. Annahme nach Damodaran, dass ein
#               reifes Unternehmen risikoseitig zum Marktdurchschnitt
#               (beta = 1,0) konvergiert. Siehe WI-Projekt Kap. 3 ("Beta_stable").
BETA_STABLE  = 1.0
# WD_STABLE   : Fremdkapitalquote in der stabilen Phase (FALLBACK-Annahme).
#               Nach Damodaran wird die FK-Quote in der stabilen Phase auf den
#               BRANCHENDURCHSCHNITT angehoben (3M-Beispiel: 8,48 % -> 20 %),
#               weil reife Unternehmen weniger riskant sind und mehr Fremd-
#               kapital tragen koennen. Dieser Branchenwert wird im Modell
#               primaer ueber branchen_fremdkapitalquote() aus den Peers
#               desselben Sektors berechnet. Der hier gesetzte Wert von 10 %
#               dient NUR als Fallback, falls fuer eine Branche zu wenige Peers
#               vorliegen; er wird in type_adjustments() typspezifisch
#               verfeinert (Growth/Young Growth 5 %, Declining 20 %).
WD_STABLE    = 0.10
# MIN_PEERS_BRANCHE : Mindestanzahl an Peer-Unternehmen mit verwertbaren Daten,
#               ab der ein berechneter Branchendurchschnitt als belastbar gilt.
#               Wird die Schwelle unterschritten, faellt das Modell auf den
#               typspezifischen Fallback (type_adjustments / WD_STABLE) zurueck.
MIN_PEERS_BRANCHE = 5
# BRANCHEN_METHODE : Aggregationsmethode fuer den Branchendurchschnitt.
#               "median"     -> Median der unternehmensindividuellen FK-Quoten.
#                               DEFAULT: robust gegen Ausreisser (z. B. einzelne
#                               extrem verschuldete Unternehmen), was in einem
#                               automatisierten Modell ohne manuelle Daten-
#                               bereinigung entscheidend ist. Damodaran bereinigt
#                               seine Branchendaten haendisch; im regelbasierten
#                               Modell uebernimmt der Median diese Robustheit.
#               "aggregiert" -> Summe(Debt) / Summe(MarketCap + Debt) der Branche
#                               (Damodarans wertgewichtete Methodik; reagiert
#                               jedoch empfindlich auf einzelne Ausreisser).
BRANCHEN_METHODE = "median"
# PROJECTION_YEARS : Expliziter Prognosehorizont. Damodaran empfiehlt 10 Jahre
#               als Standard; jenseits davon dominiert der Terminal Value.
#               Siehe WI-Projekt Kap. 5.1.3.
PROJECTION_YEARS = 10

# --- Stabile-Phase-Deckelungen (Ueberrenditen sind nicht ewig haltbar) ------
# ROC_STABLE_SPREAD : Aufschlag auf den WACC als Obergrenze fuer ROC_stable.
#               Damodaran nennt im "Little Book of Valuation" einen Korridor
#               von 4-5 % als nachhaltiges Mass fuer Ueberrenditen; das Modell
#               waehlt konservativ den oberen Rand (5 %). FCFF-Pfad.
ROC_STABLE_SPREAD = 0.05
# ROE_STABLE_SPREAD : Analoge Obergrenze fuer ROE_stable im FCFE-Pfad:
#               ROE_stable = MIN(ROE, Cost_of_Equity_stable + 5 %).
ROE_STABLE_SPREAD = 0.05

# --- Sektoren, die als "Financial" klassifiziert werden ---------------------
FINANCIAL_SECTORS = {
    "financial services", "banking", "insurance", "banks",
    "asset management", "capital markets", "financial",
}

# --- Cache fuer berechnete Branchendurchschnitte ----------------------------
# Schluessel: Sektor (lowercase). Wert: (fk_quote_oder_None, n_peers).
# Verhindert, dass das Branchen-Universum bei jeder Einzelbewertung neu aus
# der ZIP gelesen wird (analog zum Caching-Gedanken der computed_inputs-
# Collection im WI-Projekt).
_BRANCHEN_CACHE = {}


# ============================================================================
# ZIP-HILFSFUNKTIONEN
# ============================================================================
def _read_json(zip_path: str, entry: str):
    with zipfile.ZipFile(zip_path) as z:
        with z.open(entry) as f:
            return json.load(f)


def _sum_year(records: list, year: int, fields: list) -> dict:
    """
    Summiert GuV- und Cashflow-Felder ueber alle 4 Quartale eines Jahres.
    Hintergrund: Die ZIPs enthalten echte Quartalsdaten; fuer eine DCF-Bewertung
    werden Jahreswerte benoetigt (Summe Q1-Q4).
    """
    quarters = [r for r in records if str(r.get("calendarYear", "")) == str(year)]
    if not quarters:
        return {}
    result = {"date": "", "calendarYear": year, "period": "FY_calc"}
    for f in fields:
        result[f] = sum(r.get(f) or 0 for r in quarters)
    q4 = [r for r in quarters if r.get("period") == "Q4"]
    if q4:
        result["date"] = q4[0].get("date", "")
    return result


def _bs_year(records: list, year: int) -> dict:
    """Bilanz: Q4-Stichtag des Jahres (Momentaufnahme, nicht summierbar)."""
    hits = [r for r in records
            if str(r.get("calendarYear", "")) == str(year) and r.get("period") == "Q4"]
    return hits[0] if hits else {}


def _available_years(records: list) -> list:
    """Alle Jahre mit vollstaendigem Datensatz (mind. 4 Quartale)."""
    from collections import Counter
    counts = Counter(str(r.get("calendarYear", "")) for r in records)
    return sorted([int(y) for y, c in counts.items() if c >= 4], reverse=True)


# ============================================================================
# BRANCHENDURCHSCHNITT FREMDKAPITALQUOTE (Damodaran: FK-Quote_stable)
# ============================================================================
# Methodik nach Damodaran, "The Little Book of Valuation":
#   In der stabilen Phase wird die Fremdkapitalquote nicht aus der aktuellen
#   Kapitalstruktur fortgeschrieben, sondern auf den Branchendurchschnitt
#   angehoben. Beispiel 3M: Anhebung von 8,48 % (Hochwachstum) auf den
#   Industriedurchschnitt von 20 % (stabile Phase). Begruendung: Reife
#   Unternehmen sind weniger riskant und tragen typischerweise mehr Fremd-
#   kapital (analog zur Beta-Anpassung Richtung 1,0).
#
# Umsetzung im Modell:
#   Da der zugrunde liegende Datensatz auf die S&P-500-Unternehmen begrenzt
#   ist, wird der Branchendurchschnitt aus den Peers desselben Sektors INNERHALB
#   des Datensatzes berechnet. Das ist eine sehr gute Naeherung an Damodarans
#   globalen Branchenschnitt fuer US-Large-Caps. Es werden konsequent
#   MARKTWERTE verwendet (Market Cap + Debt), wie es die WACC-Gewichtung und
#   Damodaran verlangen.
#
# Robustheit:
#   - Leere Profile (im Datensatz als "[]" gespeichert) und Peers ohne
#     verwertbare Market-Cap-/Debt-Daten werden uebersprungen.
#   - Liegen weniger als MIN_PEERS_BRANCHE verwertbare Peers vor, gibt die
#     Funktion None zurueck und das Modell nutzt den typspezifischen Fallback.
# ----------------------------------------------------------------------------
def branchen_fremdkapitalquote(sector: str, sp_zip: str,
                                methode: str = BRANCHEN_METHODE,
                                prefix: str = "total_sp_data") -> tuple:
    """
    Berechnet die durchschnittliche Marktwert-Fremdkapitalquote der Branche
    aus allen Peers desselben Sektors im Datensatz.

    Rueckgabe: (fk_quote, n_peers)
      - fk_quote = None, falls weniger als MIN_PEERS_BRANCHE verwertbare Peers.
      - n_peers  = Anzahl der tatsaechlich einbezogenen Peer-Unternehmen.

    Ergebnis wird je Sektor gecacht (_BRANCHEN_CACHE).
    """
    if not sector:
        return None, 0

    key = sector.strip().lower()
    if key in _BRANCHEN_CACHE:
        return _BRANCHEN_CACHE[key]

    summe_debt = 0.0
    summe_kap  = 0.0
    einzelquoten = []
    n = 0

    with zipfile.ZipFile(sp_zip) as z:
        names = z.namelist()
        prof_files = [nm for nm in names
                      if nm.startswith(prefix + "/") and nm.endswith("_Profile.json")]

        for pf in prof_files:
            ticker = pf.split("/")[-1].replace("_Profile.json", "")
            try:
                with z.open(pf) as f:
                    raw = json.load(f)
                p = raw[0] if isinstance(raw, list) and raw else raw
                if not isinstance(p, dict):
                    continue  # leeres Profil "[]"
                if (p.get("sector", "") or "").strip().lower() != key:
                    continue

                mcap = p.get("mktCap") or 0
                if mcap <= 0:
                    continue

                # Bilanz des Peers laden (juengster Q4-Stichtag)
                with z.open(f"{prefix}/{ticker}_BalanceSheet.json") as f:
                    bs_raw = json.load(f)
                if not isinstance(bs_raw, list) or not bs_raw:
                    continue
                q4 = [r for r in bs_raw
                      if r.get("period") == "Q4" and r.get("totalDebt") is not None]
                if not q4:
                    continue
                q4.sort(key=lambda r: r.get("date", ""), reverse=True)
                debt = q4[0].get("totalDebt") or 0

                if (mcap + debt) <= 0:
                    continue

                summe_debt += debt
                summe_kap  += (mcap + debt)
                einzelquoten.append(debt / (mcap + debt))
                n += 1
            except Exception:
                continue  # einzelner Peer fehlerhaft -> ueberspringen

    if n < MIN_PEERS_BRANCHE:
        result = (None, n)
    elif methode == "aggregiert":
        result = (summe_debt / summe_kap if summe_kap else None, n)
    else:  # "median" (Default, ausreisserrobust)
        result = (statistics.median(einzelquoten), n)

    _BRANCHEN_CACHE[key] = result
    return result


# ============================================================================
# UNTERNEHMENSTYP-KLASSIFIKATION (Damodaran IF-Logik, Tabelle 4.2)
# ============================================================================
def classify_company(sector: str, g_hist: float, ebit: float, fcff0: float) -> str:
    """
    Mehrstufige IF-Abfrage nach Damodaran (Tabelle 4.2 WI-Projekt):
      1. Financial    -> Sektor ist Finanzdienstleistung   -> FCFE-Pfad
      2. Young Growth -> Rev. Growth > 20 % UND EBIT < 0
      3. Growth       -> Rev. Growth > 10 % UND EBIT > 0
      4. Declining    -> Rev. Growth < 0 %
      5. Mature       -> 0 % <= g <= 10 % UND FCFF > 0 (Standardfall)

    Hinweis zur Mature-Bedingung:
      Die Doku (Tabelle 4.2) definiert Mature als
      "0 % <= Rev. Growth <= 10 % AND FCFF > 0". Diese FCFF-Bedingung wird hier
      explizit geprueft, damit Code und Dokument konsistent sind. Faellt ein
      Unternehmen in keine der definierten Kategorien (z. B. moderates Wachstum
      bei negativem FCFF), wird es als "Unclassified" markiert und konservativ
      ueber den FCFF-Standardpfad bewertet.

    Cyclical wird nicht automatisch erkannt (methodische Grenze Kap. 9.4):
      Die zuverlaessige Trennung zyklischer Schwankungen von strukturellen
      Trends erfordert eine manuelle Zyklusdefinition je Branche und ist
      automatisiert nicht verlaesslich umsetzbar.
    """
    sector_lower = (sector or "").lower()
    if any(fs in sector_lower for fs in FINANCIAL_SECTORS):
        return "Financial"
    if g_hist > 0.20 and ebit < 0:
        return "Young Growth"
    if g_hist > 0.10 and ebit > 0:
        return "Growth"
    if g_hist < 0.0:
        return "Declining"
    if 0.0 <= g_hist <= 0.10 and fcff0 > 0:
        return "Mature"
    # Kein definierter Typ getroffen (z. B. moderates Wachstum, aber FCFF <= 0):
    # konservativ als nicht eindeutig klassifiziert markieren.
    return "Unclassified"


def type_adjustments(company_type: str, wacc: float, rf: float,
                     g_hist: float, roic: float, op_margin: float) -> dict:
    """
    Typspezifische Modellanpassungen nach Damodaran (nur FCFF-Pfad).

    Zweck und Einordnung:
      Damodaran modelliert die stabile Phase je nach Lebenszyklusphase
      unterschiedlich. Diese Funktion liefert typspezifische Overrides fuer:
        - g_stable_override   : Deckelung/Anker der ewigen Wachstumsrate
        - roc_stable_override : Obergrenze der Kapitalrendite stabile Phase
        - wd_stable_override  : Fremdkapitalquote stabile Phase (FALLBACK)

    WICHTIG zur Fremdkapitalquote (wd_stable_override):
      Diese typbasierten FK-Quoten dienen nur als FALLBACK. Primaer wird der
      aus den Branchen-Peers berechnete Branchendurchschnitt verwendet (siehe
      branchen_fremdkapitalquote() und run_dcf()). Nur wenn fuer eine Branche
      zu wenige Peers vorliegen, greifen diese typspezifischen Werte.

      Gibt eine Funktion fuer ein Feld None zurueck, bleibt der jeweilige
      Standardwert aus run_dcf()/Konfiguration unveraendert.

    Hinweis: "Mature" nutzt bewusst keine Overrides (reines Grundmodell).
    "Unclassified" wird wie "Mature" behandelt (konservativer Standardfall).
    """
    if company_type in ("Mature", "Unclassified"):
        return {
            "g_stable_override":   None,
            "roc_stable_override": None,
            "wd_stable_override":  None,
            "hinweis": ["Standardmodell (Mature): keine typspezifischen Anpassungen."],
        }

    if company_type == "Growth":
        return {
            "g_stable_override":   min(rf, g_hist),
            "roc_stable_override": min(roic, wacc + 0.10),
            "wd_stable_override":  0.05,
            "hinweis": [
                "Growth: ROC_stable = MIN(ROIC, WACC+10%) - Ueberrenditen halten laenger an.",
                "        WD_stable-Fallback = 5% (falls Branchenschnitt fehlt).",
            ],
        }

    if company_type == "Young Growth":
        return {
            "g_stable_override":   min(rf, g_hist) if g_hist > 0 else rf * 0.5,
            "roc_stable_override": wacc + 0.02,
            "wd_stable_override":  0.05,
            "hinweis": [
                "Young Growth: ROC_stable = WACC+2% - hohes Risiko, Pfad zur Profitabilitaet unsicher.",
                "              WD_stable-Fallback = 5% (falls Branchenschnitt fehlt).",
                "              Hinweis: Negativer FCFF -> TV dominiert Bewertung stark.",
            ],
        }

    if company_type == "Declining":
        return {
            "g_stable_override":   max(0.0, min(rf * 0.5, g_hist)),
            "roc_stable_override": min(roic if roic > 0 else wacc, wacc + 0.02),
            "wd_stable_override":  0.20,
            "hinweis": [
                "Declining: g_stable = MAX(0, MIN(rf/2, g_hist)) - kein negatives TV-Wachstum.",
                "           ROC_stable konservativ, WD_stable-Fallback = 20%.",
            ],
        }

    # Financial wird ueber den FCFE-Pfad bewertet; keine FCFF-Anpassungen noetig.
    return {
        "g_stable_override":   None,
        "roc_stable_override": None,
        "wd_stable_override":  None,
        "hinweis": [],
    }


# ============================================================================
# TICKER-AUFLOESUNG
# ============================================================================
def resolve_ticker(query: str, sp_zip: str) -> str:
    candidate = query.strip().upper()
    with zipfile.ZipFile(sp_zip) as z:
        all_names = z.namelist()
        if f"total_sp_data/{candidate}_Profile.json" in all_names:
            return candidate
        query_lower = query.strip().lower()
        for name in all_names:
            if not (name.startswith("total_sp_data/") and name.endswith("_Profile.json")):
                continue
            with z.open(name) as f:
                data = json.load(f)
            profile = data[0] if isinstance(data, list) and data else data
            if not isinstance(profile, dict):
                continue
            if query_lower in profile.get("companyName", "").lower():
                ticker = name.split("/")[-1].replace("_Profile.json", "")
                print(f"  -> '{query}' aufgeloest zu Ticker: {ticker}")
                return ticker
    raise ValueError(
        f"Kein Ticker fuer '{query}' gefunden.\n"
        "  Tipp: Nutze den exakten Ticker (z.B. AAPL) oder einen Namensteil (z.B. 'Apple')."
    )


# ============================================================================
# DATENABRUF
# ============================================================================
# Felder die summiert werden (Flussgroessen: GuV + Cashflow)
INC_FIELDS = [
    "revenue", "operatingIncome", "interestExpense", "incomeTaxExpense",
    "incomeBeforeTax", "depreciationAndAmortization", "netIncome",
]
CF_FIELDS = [
    "capitalExpenditure", "depreciationAndAmortization", "changeInWorkingCapital",
    "netIncome", "dividendsPaid",
]


def _q4_shares(records: list, year: int) -> float:
    """Verwaesserte Aktienanzahl aus dem Q4-Eintrag des Jahres (Stichtagswert)."""
    q4 = [r for r in records
          if str(r.get("calendarYear", "")) == str(year)
          and r.get("period") == "Q4"
          and r.get("weightedAverageShsOutDil")]
    return q4[0]["weightedAverageShsOutDil"] if q4 else 0.0


def _stichtag_price_and_mktcap(eod_records: list, bs_date: str,
                                shares: float, fallback_price: float) -> tuple:
    """Aktienkurs und Market Cap zum Bilanzstichtag aus historischen EOD-Kursen."""
    if not eod_records or not bs_date:
        mkt_cap = fallback_price * shares / 1_000_000
        return fallback_price, mkt_cap

    by_date = {r["date"]: r["close"] for r in eod_records}

    from datetime import date, timedelta
    try:
        dd = date.fromisoformat(bs_date)
    except ValueError:
        return fallback_price, fallback_price * shares / 1_000_000

    price = None
    for offset in range(6):
        candidate = (dd - timedelta(days=offset)).isoformat()
        if candidate in by_date:
            price = by_date[candidate]
            break
    if price is None:
        price = fallback_price

    mkt_cap = price * shares / 1_000_000
    return price, mkt_cap


def fetch_zip_data(ticker: str, sp_zip: str, ratios_zip: str,
                   target_year=None) -> dict:
    """
    Liest alle DCF-Rohdaten aus den lokalen ZIP-Dateien.
    Enthaelt sowohl FCFF- als auch FCFE-Groessen (Net Income, Dividends).
    """
    prefix = "total_sp_data"

    prof_raw = _read_json(sp_zip, f"{prefix}/{ticker}_Profile.json")
    p = prof_raw[0] if isinstance(prof_raw, list) and prof_raw else prof_raw

    inc_all = _read_json(sp_zip, f"{prefix}/{ticker}_IncomeStatement.json")
    cf_all  = _read_json(sp_zip, f"{prefix}/{ticker}_CashflowStatement.json")
    bs_all  = _read_json(sp_zip, f"{prefix}/{ticker}_BalanceSheet.json")

    try:
        eod_raw = _read_json(sp_zip, f"{prefix}/{ticker}_eod_prices.json")
        eod_records = eod_raw.get("historical", [])
    except Exception:
        eod_records = []

    avail = _available_years(inc_all)
    if not avail:
        raise ValueError(f"Keine vollstaendigen Jahresdaten fuer {ticker}.")

    if target_year is not None:
        if target_year not in avail:
            raise ValueError(
                f"Jahr {target_year} fuer {ticker} nicht verfuegbar (mind. 4 Quartale).\n"
                f"  Verfuegbare Jahre: {avail}"
            )
        fy  = target_year
        pfy = target_year - 1
    else:
        fy  = avail[0]
        pfy = fy - 1

    i0 = _sum_year(inc_all, fy,  INC_FIELDS)
    i1 = _sum_year(inc_all, pfy, INC_FIELDS)
    if not i1:
        i1 = i0

    c0 = _sum_year(cf_all, fy, CF_FIELDS)

    b0 = _bs_year(bs_all, fy)
    b1 = _bs_year(bs_all, pfy) or b0

    if not i0 or not c0 or not b0:
        raise ValueError(f"Unvollstaendige Daten fuer {ticker} FY{fy}.")

    MM = 1_000_000

    shares_raw = _q4_shares(inc_all, fy)
    if not shares_raw:
        shares_raw = p.get("sharesOutstanding") or 1

    bs_date = b0.get("date", "")
    fallback_price = p.get("price") or 0
    price, mkt_cap_raw = _stichtag_price_and_mktcap(
        eod_records, bs_date, shares_raw, fallback_price
    )

    # Net Income: bevorzugt aus GuV, sonst aus Cashflow
    net_income_fy = i0.get("netIncome") or c0.get("netIncome") or 0
    net_income_py = i1.get("netIncome") or 0

    d = {
        # ---- FCFF-Rohdaten (Mio. $) ----
        "revenue_fy"        : i0["revenue"] / MM,
        "revenue_py"        : i1["revenue"] / MM,
        "ebit"              : i0["operatingIncome"] / MM,
        "interest_expense"  : (abs(i0.get("interestExpense") or 0)
                               or abs(i0.get("interestIncome") or 0)
                               or 1.0) / MM or 1e-9,
        "tax_expense"       : i0["incomeTaxExpense"] / MM,
        "income_before_tax" : i0["incomeBeforeTax"] / MM,
        "capex"             : abs(c0["capitalExpenditure"]) / MM,
        "dna"               : c0["depreciationAndAmortization"] / MM,
        "delta_wc"          : c0.get("changeInWorkingCapital", 0) / MM,
        "bv_equity_fy"      : b0["totalStockholdersEquity"] / MM,
        "total_debt_fy"     : b0["totalDebt"] / MM,
        "cash_fy"           : b0["cashAndCashEquivalents"] / MM,
        "bv_equity_py"      : b1["totalStockholdersEquity"] / MM,
        "total_debt_py"     : b1["totalDebt"] / MM,
        "cash_py"           : b1["cashAndCashEquivalents"] / MM,
        "market_cap"        : mkt_cap_raw,
        "price"             : price,
        "shares"            : shares_raw / MM,
        "beta"              : p.get("beta") or 1.0,
        "rf"                : RF_DEFAULT,
        "erp"               : ERP_DEFAULT,
        "st_invest"         : (b0.get("shortTermInvestments") or 0) / MM,
        "lt_invest"         : (b0.get("longTermInvestments")  or 0) / MM,
        "beta_stable"       : BETA_STABLE,
        "wd_stable"         : WD_STABLE,
        # ---- FCFE-Rohdaten (Mio. $) ----
        "net_income_fy"     : net_income_fy / MM,
        "net_income_py"     : net_income_py / MM,
        "dividends_paid"    : abs(c0.get("dividendsPaid", 0)) / MM,
        # ---- Meta ----
        "company"           : p.get("companyName", ticker),
        "sector"            : p.get("sector", ""),
        "ticker"            : ticker,
        "_fy_date"          : b0.get("date", "?"),
        "_fy_year"          : fy,
        "_available_years"  : avail,
        "_sp_zip"           : sp_zip,
    }
    return d


# ============================================================================
# SYNTHETISCHES RATING -> DEFAULT SPREAD
# ============================================================================
# Quelle: Damodaran, "Ratings, Interest Coverage Ratios and Default Spreads"
#   Online-Datensatz, NYU Stern School of Business.
#   URL: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ratings.html
#   Tabelle: Large non-financial service firms (Market Cap > $5 Mrd.)
#   Stand der Daten: Januar 2026.
#
# Die Tabelle bildet den Zinsdeckungsgrad (ICR = EBIT / Zinsaufwand) auf ein
# synthetisches Rating und den zugehoerigen Default Spread ab. Der Spread wird
# auf den risikofreien Zins addiert, um die (pre-tax) Fremdkapitalkosten zu
# schaetzen. Hoeherer ICR -> besseres Rating -> niedrigerer Spread.
#
# WICHTIG: Diese Werte muessen exakt mit Tabelle 3.1 im WI-Projekt
#          uebereinstimmen. Bei einer Aktualisierung der Quelle sind BEIDE
#          Stellen synchron anzupassen.
#
# Aufbau jeder Zeile: (Untergrenze_ICR_inklusive, Rating, Default_Spread)
# Die Liste ist absteigend nach ICR sortiert; die erste passende Schwelle gilt.
# ----------------------------------------------------------------------------
RATING_TABLE = [
    (8.50, "Aaa/AAA", 0.0040),
    (6.50, "Aa2/AA",  0.0055),
    (5.50, "A1/A+",   0.0070),
    (4.25, "A2/A",    0.0078),
    (3.00, "A3/A-",   0.0089),
    (2.50, "Baa2/BBB", 0.0111),
    (2.25, "Ba1/BB+", 0.0138),
    (2.00, "Ba2/BB",  0.0184),
    (1.75, "B1/B+",   0.0275),
    (1.50, "B2/B",    0.0321),
    (1.25, "B3/B-",   0.0509),
    (0.80, "Caa/CCC", 0.0885),
    (0.65, "Ca2/CC",  0.1261),
    (0.20, "C2/C",    0.1600),
    (-1e9, "D2/D",    0.1900),
]


def synthetic_rating(icr: float) -> tuple:
    """
    Gibt (Rating, Default Spread) fuer einen gegebenen Zinsdeckungsgrad zurueck.
    Nutzt die aktuelle Damodaran-Large-Cap-Tabelle (siehe RATING_TABLE).
    """
    for threshold, rating, spread in RATING_TABLE:
        if icr >= threshold:
            return rating, spread
    return "D2/D", 0.1900


def default_spread(icr: float) -> float:
    """Nur der Default Spread (Rueckwaertskompatibilitaet)."""
    return synthetic_rating(icr)[1]


# ============================================================================
# DCF-RECHNUNG FCFF (1:1 Excel-Formeln) - nicht-finanzielle Unternehmen
# ============================================================================
def run_dcf(d: dict) -> dict:
    # -- SCHRITT 1: Eigenberechnungen --
    t         = d["tax_expense"] / d["income_before_tax"]
    ic_tm1    = d["bv_equity_py"] + d["total_debt_py"] - d["cash_py"]
    at_ebit   = d["ebit"] * (1 - t)
    roic      = at_ebit / ic_tm1
    reinvest  = d["capex"] - d["dna"] + (-d["delta_wc"])
    rr        = reinvest / at_ebit
    fcff0     = at_ebit - reinvest
    g_hist    = (d["revenue_fy"] - d["revenue_py"]) / d["revenue_py"]
    r_e       = d["rf"] + d["beta"] * d["erp"]
    icr       = d["ebit"] / d["interest_expense"]
    rating, spread = synthetic_rating(icr)
    r_d       = (d["rf"] + spread) * (1 - t)
    w_e       = d["market_cap"] / (d["market_cap"] + d["total_debt_fy"])
    w_d       = 1 - w_e
    wacc      = w_e * r_e + w_d * r_d

    g_stable    = min(d["rf"], g_hist)
    roc_stable  = min(roic, wacc + ROC_STABLE_SPREAD)
    rr_stable   = g_stable / roc_stable
    r_e_stable  = d["rf"] + d["beta_stable"] * d["erp"]
    non_op      = d["cash_fy"] + d["st_invest"] + d["lt_invest"]
    op_margin   = d["ebit"] / d["revenue_fy"]

    company_type = classify_company(d["sector"], g_hist, d["ebit"], fcff0)
    adj = type_adjustments(company_type, wacc, d["rf"], g_hist, roic, op_margin)

    if adj["g_stable_override"] is not None:
        g_stable = adj["g_stable_override"]
    if adj["roc_stable_override"] is not None:
        roc_stable = adj["roc_stable_override"]

    # -- Fremdkapitalquote_stable: BRANCHENDURCHSCHNITT nach Damodaran --
    # Primaerquelle: aus den Branchen-Peers berechneter Marktwert-Durchschnitt
    # (Median, ausreisserrobust). Fallback (zu wenige Peers): typspezifischer
    # Wert bzw. Konfig-Default.
    wd_branche, n_peers = branchen_fremdkapitalquote(d["sector"], d["_sp_zip"])
    if wd_branche is not None:
        wd_stable_eff = wd_branche
        wd_quelle = f"Branchenschnitt {d['sector']} (n={n_peers}, {BRANCHEN_METHODE})"
    else:
        wd_stable_eff = (adj["wd_stable_override"]
                         if adj["wd_stable_override"] is not None else d["wd_stable"])
        wd_quelle = f"Fallback {company_type} (nur n={n_peers} Peers < {MIN_PEERS_BRANCHE})"

    rr_stable   = g_stable / roc_stable if roc_stable != 0 else 0
    wacc_stable = (1 - wd_stable_eff) * r_e_stable + wd_stable_eff * r_d

    # -- SCHRITT 2: 10-Jahres-Projektion --
    n           = PROJECTION_YEARS
    revenue     = d["revenue_fy"]
    pv_fcff_sum = 0.0
    disc        = 1.0
    rows        = []

    for j in range(1, n + 1):
        g_t        = g_hist * (n - j) / n + g_stable * j / n
        revenue    = revenue * (1 + g_t)
        ebit_t     = revenue * op_margin
        at_ebit_t  = ebit_t * (1 - t)
        rr_t       = rr * (n - j) / n + rr_stable * j / n
        reinvest_t = at_ebit_t * rr_t
        fcff_t     = at_ebit_t - reinvest_t
        disc       = disc * (1 + wacc)
        pv         = fcff_t / disc
        pv_fcff_sum += pv
        rows.append({
            "j": j, "g_t": g_t, "revenue": revenue, "ebit_t": ebit_t,
            "at_ebit_t": at_ebit_t, "rr_t": rr_t, "fcff_t": fcff_t,
            "disc": disc, "pv": pv,
        })

    # -- SCHRITT 3: Terminal Value --
    rev_term     = revenue * (1 + g_stable)
    ebit_term    = rev_term * op_margin
    at_ebit_term = ebit_term * (1 - t)
    fcff_term    = at_ebit_term * (1 - rr_stable)
    tv           = fcff_term / (wacc_stable - g_stable) if (wacc_stable - g_stable) != 0 else 0
    pv_tv        = tv / disc

    # -- SCHRITT 4: Equity Value & fairer Aktienkurs --
    ev           = pv_fcff_sum + pv_tv
    equity_value = ev + non_op - d["total_debt_fy"]
    fair_value   = equity_value / d["shares"]
    deviation    = (fair_value - d["price"]) / d["price"]
    undervalued  = fair_value > d["price"]
    tv_share     = pv_tv / ev if ev else 0

    return {
        "method": "FCFF",
        "t": t, "ic_tm1": ic_tm1, "at_ebit": at_ebit, "roic": roic,
        "reinvest": reinvest, "rr": rr, "fcff0": fcff0, "g_hist": g_hist,
        "r_e": r_e, "icr": icr, "rating": rating, "spread": spread, "r_d": r_d,
        "w_e": w_e, "w_d": w_d, "wacc": wacc,
        "g_stable": g_stable, "roc_stable": roc_stable, "rr_stable": rr_stable,
        "r_e_stable": r_e_stable, "wacc_stable": wacc_stable,
        "non_op": non_op, "op_margin": op_margin,
        "rows": rows,
        "rev_term": rev_term, "fcff_term": fcff_term, "tv": tv, "pv_tv": pv_tv,
        "pv_fcff_sum": pv_fcff_sum, "ev": ev, "equity_value": equity_value,
        "fair_value": fair_value, "price": d["price"],
        "deviation": deviation, "undervalued": undervalued, "tv_share": tv_share,
        "company_type": company_type, "type_hinweis": adj["hinweis"],
        "wd_stable_eff": wd_stable_eff, "wd_quelle": wd_quelle, "wd_n_peers": n_peers,
    }


# ============================================================================
# DCF-RECHNUNG FCFE (Free Cash Flow to Equity) - Finanzunternehmen
# Logik analog WI-Projekt Kap. 8 (JPMorgan):
#   ROE, Equity Reinvestment, FCFE, Diskontierung mit Cost of Equity,
#   Ergebnis ist direkt der Equity Value (kein Umweg ueber Enterprise Value).
# ============================================================================
def run_dcf_fcfe(d: dict) -> dict:
    ni        = d["net_income_fy"]
    ni_py     = d["net_income_py"]
    eq_fy     = d["bv_equity_fy"]
    eq_py     = d["bv_equity_py"]

    # -- SCHRITT 1: Eigenberechnungen (FCFE-Pfad) --
    roe         = ni / eq_py if eq_py else 0
    eq_reinvest = eq_fy - eq_py
    eq_rr       = eq_reinvest / ni if ni else 0
    fcfe0       = ni - eq_reinvest
    g_fund      = eq_rr * roe
    g_hist_ni   = (ni - ni_py) / ni_py if ni_py else 0
    payout      = d["dividends_paid"] / ni if ni else 0
    r_e         = d["rf"] + d["beta"] * d["erp"]
    r_e_stable  = d["rf"] + d["beta_stable"] * d["erp"]

    # g_stable: fundamentales g als Anker; bei negativem g Fallback auf
    # historisches Net-Income-Wachstum (analog g_stable-Logik Kap. 3).
    g_anchor = g_fund if g_fund > 0 else g_hist_ni
    g_stable = min(d["rf"], g_anchor)

    # ROE_stable gedeckelt; Equity Reinvestment Rate_stable konsistent
    roe_stable = min(roe, r_e_stable + ROE_STABLE_SPREAD)
    eq_rr_stable = g_stable / roe_stable if roe_stable else 0

    # -- SCHRITT 2: 10-Jahres-Projektion --
    n          = PROJECTION_YEARS
    net_income = ni
    pv_fcfe_sum = 0.0
    disc        = 1.0
    rows        = []

    for j in range(1, n + 1):
        g_t        = g_anchor * (n - j) / n + g_stable * j / n
        net_income = net_income * (1 + g_t)
        rr_t       = eq_rr * (n - j) / n + eq_rr_stable * j / n
        fcfe_t     = net_income * (1 - rr_t)
        disc       = disc * (1 + r_e)
        pv         = fcfe_t / disc
        pv_fcfe_sum += pv
        rows.append({
            "j": j, "g_t": g_t, "net_income": net_income,
            "rr_t": rr_t, "fcfe_t": fcfe_t, "disc": disc, "pv": pv,
        })

    # -- SCHRITT 3: Terminal Value (FCFE) --
    ni_term   = net_income * (1 + g_stable)
    fcfe_term = ni_term * (1 - eq_rr_stable)
    tv        = fcfe_term / (r_e_stable - g_stable) if (r_e_stable - g_stable) != 0 else 0
    pv_tv     = tv / disc

    # -- SCHRITT 4: Equity Value direkt (kein Enterprise Value) --
    equity_value = pv_fcfe_sum + pv_tv
    fair_value   = equity_value / d["shares"]
    deviation    = (fair_value - d["price"]) / d["price"]
    undervalued  = fair_value > d["price"]
    tv_share     = pv_tv / equity_value if equity_value else 0

    hinweis = [
        "Financial -> FCFE-Pfad: Diskontierung mit Cost of Equity, Ergebnis = Equity Value.",
        "Equity Reinvestment = Veraenderung des bilanziellen Eigenkapitals (vereinfacht).",
        "Bei starken Aktienrueckkaeufen unterschaetzt dieser Ansatz die Kapitalrueckfuehrung;",
        "Damodaran empfiehlt fuer Banken praezisere Verfahren (Excess Return / DDM).",
    ]

    return {
        "method": "FCFE",
        "roe": roe, "eq_reinvest": eq_reinvest, "eq_rr": eq_rr, "fcfe0": fcfe0,
        "g_fund": g_fund, "g_hist_ni": g_hist_ni, "payout": payout,
        "r_e": r_e, "r_e_stable": r_e_stable,
        "g_anchor": g_anchor, "g_stable": g_stable,
        "roe_stable": roe_stable, "eq_rr_stable": eq_rr_stable,
        "ni": ni, "ni_py": ni_py, "eq_fy": eq_fy, "eq_py": eq_py,
        "rows": rows,
        "ni_term": ni_term, "fcfe_term": fcfe_term, "tv": tv, "pv_tv": pv_tv,
        "pv_fcfe_sum": pv_fcfe_sum, "equity_value": equity_value,
        "fair_value": fair_value, "price": d["price"],
        "deviation": deviation, "undervalued": undervalued, "tv_share": tv_share,
        "company_type": "Financial", "type_hinweis": hinweis,
    }


# ============================================================================
# AUSGABE-HILFSFUNKTION
# ============================================================================
def W(label: str, value: str, indent: int = 4) -> str:
    return " " * indent + f"{label:<38} {value}"


def _empfehlung(dev: float) -> str:
    if dev >= 0.20:
        return "KAUFEN - Sicherheitsmarge > 20 %"
    elif dev >= 0.0:
        return "BEOBACHTEN/HALTEN - leicht unterbewertet"
    elif dev > -0.20:
        return "HALTEN/VORSICHT - leicht ueberbewertet"
    return "NICHT KAUFEN - deutliche Ueberbewertung"


# ============================================================================
# AUSGABE FCFF
# ============================================================================
def print_result(d: dict, r: dict):
    sep = "=" * 68
    line = "-" * 68
    dev     = r["deviation"]
    abs_dev = r["fair_value"] - r["price"]
    bewertung = "UNTERBEWERTET" if r["undervalued"] else "UEBERBEWERTET"

    print(sep)
    print(f"  DCF-Bewertung  |  {d['company']} ({d['ticker']})")
    print(f"  Methode        |  Damodaran (FCFF - nicht-finanziell)")
    print(f"  Daten          |  FY {d['_fy_year']}  ({d['_fy_date']})")
    print(f"  Unternehmenstyp|  {r['company_type']}")
    print(sep)

    for h in r.get("type_hinweis", []):
        print(f"  {h}")
    if r.get("type_hinweis"):
        print()

    print("\n  -- SCHRITT 1: ROHDATEN (Mio. $, Jahressumme Q1-Q4) -----------")
    print(W("Revenue FY",          f"${d['revenue_fy']:>12,.1f}"))
    print(W("Revenue Vorjahr",     f"${d['revenue_py']:>12,.1f}"))
    print(W("EBIT",                f"${d['ebit']:>12,.1f}"))
    print(W("Interest Expense",    f"${d['interest_expense']:>12,.1f}"))
    print(W("Income Tax Expense",  f"${d['tax_expense']:>12,.1f}"))
    print(W("Income Before Tax",   f"${d['income_before_tax']:>12,.1f}"))
    print(W("CapEx",               f"${d['capex']:>12,.1f}"))
    print(W("D&A",                 f"${d['dna']:>12,.1f}"))
    print(W("Delta Working Capital", f"${d['delta_wc']:>12,.1f}"))
    print(W("BV Equity FY",        f"${d['bv_equity_fy']:>12,.1f}  (Bilanz Q4-Stichtag)"))
    print(W("Total Debt FY",       f"${d['total_debt_fy']:>12,.1f}  (Bilanz Q4-Stichtag)"))
    print(W("Cash FY",             f"${d['cash_fy']:>12,.1f}  (Bilanz Q4-Stichtag)"))
    print(W("Market Cap",          f"${d['market_cap']:>12,.1f}"))
    print(W("Aktienkurs",          f"${d['price']:>12,.2f}"))
    print(W("Shares (Mio.)",       f"  {d['shares']:>12,.1f}"))
    print(W("Beta",                f"  {d['beta']:>12.2f}"))
    print(W("Risikofreier Zins",   f"  {d['rf']*100:>11.2f}%"))
    print(W("ERP",                 f"  {d['erp']*100:>11.2f}%"))

    print("\n  -- SCHRITT 2: EIGENBERECHNUNGEN --------------------------------")
    print(W("Steuersatz t",        f"  {r['t']*100:>10.2f}%    = Tax Expense / Income Before Tax"))
    print(W("Invested Capital (t-1)", f"${r['ic_tm1']:>12,.1f}  = BV Equity + Debt - Cash (Vorjahr)"))
    print(W("After-Tax EBIT",      f"${r['at_ebit']:>12,.1f}  = EBIT x (1 - t)"))
    print(W("ROIC",                f"  {r['roic']*100:>10.2f}%    = AT-EBIT / Invested Capital"))
    print(W("Netto-Reinvestition", f"${r['reinvest']:>12,.1f}  = CapEx - D&A + (-DeltaWC)"))
    print(W("Reinvestitionsrate (RR)", f"  {r['rr']*100:>10.2f}%    = Netto-Reinvest / AT-EBIT"))
    print(W("FCFF (Basisjahr)",    f"${r['fcff0']:>12,.1f}  = AT-EBIT - Netto-Reinvestition"))
    print(W("Hist. Umsatzwachstum", f"  {r['g_hist']*100:>10.2f}%    = (Rev_FY - Rev_VJ) / Rev_VJ"))
    print(W("Cost of Equity (CAPM)", f"  {r['r_e']*100:>10.2f}%    = rf + beta x ERP"))
    print(W("ICR (Zinsdeckungsgrad)", f"  {r['icr']:>12.2f}    = EBIT / Interest Expense"))
    print(W("Synthetisches Rating", f"  {r['rating']:>12}    (Damodaran Large-Cap-Tabelle)"))
    print(W("Default Spread",      f"  {r['spread']*100:>10.2f}%    (ICR-Tabelle nach Damodaran)"))
    print(W("Cost of Debt (after-tax)", f"  {r['r_d']*100:>10.2f}%    = (rf + Spread) x (1 - t)"))
    print(W("EK-Quote (w_e)",      f"  {r['w_e']*100:>10.2f}%    = Market Cap / (Market Cap + Debt)"))
    print(W("FK-Quote (w_d)",      f"  {r['w_d']*100:>10.2f}%    = 1 - w_e"))
    print(W("WACC",                f"  {r['wacc']*100:>10.2f}%    = w_e x r_e + w_d x r_d"))
    print()
    print(W("g_stable",            f"  {r['g_stable']*100:>10.2f}%"))
    print(W("ROC_stable",          f"  {r['roc_stable']*100:>10.2f}%"))
    print(W("RR_stable",           f"  {r['rr_stable']*100:>10.2f}%    = g_stable / ROC_stable"))
    print(W("Cost of Equity (stabil)", f"  {r['r_e_stable']*100:>10.2f}%    = rf + beta_stable x ERP"))
    print(W("FK-Quote_stable",     f"  {r['wd_stable_eff']*100:>10.2f}%    [{r['wd_quelle']}]"))
    print(W("WACC_stable",         f"  {r['wacc_stable']*100:>10.2f}%    = (1-wd_st) x r_e_st + wd_st x r_d"))
    print(W("EBIT-Marge",          f"  {r['op_margin']*100:>10.2f}%    = EBIT / Revenue_FY"))
    print(W("Nicht-op. Vermoegen", f"${r['non_op']:>12,.1f}  = Cash + ST-Invest + LT-Invest"))

    print("\n  -- SCHRITT 3: 10-JAHRES-PROJEKTION (Mio. $) -------------------")
    print(f"  {'J':>2}  {'g_t':>7}  {'Revenue':>10}  {'EBIT':>10}  "
          f"{'AT-EBIT':>10}  {'RR':>7}  {'FCFF':>10}  {'PV(FCFF)':>10}")
    print("  " + "-" * 64)
    for row in r["rows"]:
        print(f"  {row['j']:>2}  {row['g_t']*100:>6.1f}%  "
              f"{row['revenue']:>10,.0f}  {row['ebit_t']:>10,.0f}  "
              f"{row['at_ebit_t']:>10,.0f}  {row['rr_t']*100:>6.1f}%  "
              f"{row['fcff_t']:>10,.0f}  {row['pv']:>10,.0f}")
    print()
    print(W("Summe PV(FCFF) Jahre 1-10", f"${r['pv_fcff_sum']:>12,.0f} Mio."))

    print("\n  -- SCHRITT 4: TERMINAL VALUE -----------------------------------")
    print(W("Revenue Jahr 11",    f"${r['rev_term']:>12,.0f}"))
    print(W("FCFF Jahr 11",       f"${r['fcff_term']:>12,.0f}  = AT-EBIT_J11 x (1 - RR_stable)"))
    print(W("Terminal Value",     f"${r['tv']:>12,.0f}  = FCFF_J11 / (WACC_stable - g_stable)"))
    print(W("PV(Terminal Value)", f"${r['pv_tv']:>12,.0f}  = TV / (1 + WACC)^10"))
    print(W("TV-Anteil am EV",    f"  {r['tv_share']*100:>10.1f}%"))

    print("\n  -- SCHRITT 5: ENTERPRISE VALUE -> FAIRER AKTIENKURS -----------")
    print(W("Summe PV(FCFF)",     f"${r['pv_fcff_sum']:>12,.0f} Mio."))
    print(W("+ PV(Terminal Value)", f"${r['pv_tv']:>12,.0f} Mio."))
    print(W("= Enterprise Value", f"${r['ev']:>12,.0f} Mio."))
    print(W("+ Nicht-op. Vermoegen", f"${r['non_op']:>12,.0f} Mio."))
    print(W("- Total Debt",       f"${d['total_debt_fy']:>12,.0f} Mio."))
    print(W("= Equity Value",     f"${r['equity_value']:>12,.0f} Mio."))
    print(W("/ Shares (Mio.)",    f"  {d['shares']:>12,.1f}"))
    print(line)
    print(W("= Fairer Wert je Aktie", f"${r['fair_value']:>11,.2f}"))
    print(W("  Aktueller Marktpreis", f"${r['price']:>11,.2f}"))
    print(line)
    print(W("  Bewertung",        f"  {bewertung}"))
    print(W("  Abweichung",       f"  {dev*100:>+.2f}%  (${abs_dev:>+,.2f})"))
    print(W("  Empfehlung",       f"  {_empfehlung(dev)}"))
    print(sep)


# ============================================================================
# AUSGABE FCFE
# ============================================================================
def print_result_fcfe(d: dict, r: dict):
    sep = "=" * 68
    line = "-" * 68
    dev     = r["deviation"]
    abs_dev = r["fair_value"] - r["price"]
    bewertung = "UNTERBEWERTET" if r["undervalued"] else "UEBERBEWERTET"

    print(sep)
    print(f"  DCF-Bewertung  |  {d['company']} ({d['ticker']})")
    print(f"  Methode        |  Damodaran (FCFE - Finanzunternehmen)")
    print(f"  Daten          |  FY {d['_fy_year']}  ({d['_fy_date']})")
    print(f"  Unternehmenstyp|  Financial")
    print(sep)

    for h in r.get("type_hinweis", []):
        print(f"  {h}")
    print()

    print("\n  -- SCHRITT 1: ROHDATEN (Mio. $, Jahressumme Q1-Q4) -----------")
    print(W("Net Income FY",       f"${d['net_income_fy']:>12,.1f}"))
    print(W("Net Income Vorjahr",  f"${d['net_income_py']:>12,.1f}"))
    print(W("BV Equity FY",        f"${d['bv_equity_fy']:>12,.1f}  (Bilanz Q4-Stichtag)"))
    print(W("BV Equity Vorjahr",   f"${d['bv_equity_py']:>12,.1f}  (Bilanz Q4-Stichtag)"))
    print(W("Dividends Paid",      f"${d['dividends_paid']:>12,.1f}"))
    print(W("Aktienkurs",          f"${d['price']:>12,.2f}"))
    print(W("Shares (Mio.)",       f"  {d['shares']:>12,.1f}"))
    print(W("Beta",                f"  {d['beta']:>12.2f}"))
    print(W("Risikofreier Zins",   f"  {d['rf']*100:>11.2f}%"))
    print(W("ERP",                 f"  {d['erp']*100:>11.2f}%"))

    print("\n  -- SCHRITT 2: EIGENBERECHNUNGEN (FCFE-Pfad) -------------------")
    print(W("Return on Equity (ROE)", f"  {r['roe']*100:>10.2f}%    = Net Income / BV Equity(t-1)"))
    print(W("Equity Reinvestment", f"${r['eq_reinvest']:>12,.1f}  = BV Equity(t) - BV Equity(t-1)"))
    print(W("Equity Reinvestment Rate", f"  {r['eq_rr']*100:>10.2f}%    = Eq. Reinvestment / Net Income"))
    print(W("FCFE (Basisjahr)",    f"${r['fcfe0']:>12,.1f}  = Net Income - Equity Reinvestment"))
    print(W("Fundamentales g",     f"  {r['g_fund']*100:>10.2f}%    = Eq. Reinvestment Rate x ROE"))
    print(W("Hist. NI-Wachstum",   f"  {r['g_hist_ni']*100:>10.2f}%    = (NI_FY - NI_VJ) / NI_VJ"))
    print(W("Payout Ratio",        f"  {r['payout']*100:>10.2f}%    = Dividends Paid / Net Income"))
    print(W("Cost of Equity r_E",  f"  {r['r_e']*100:>10.2f}%    = rf + beta x ERP"))
    print()
    print(W("g_stable",            f"  {r['g_stable']*100:>10.2f}%    = MIN(rf, g_anchor)"))
    print(W("ROE_stable",          f"  {r['roe_stable']*100:>10.2f}%    = MIN(ROE, r_E_stable + 5%)"))
    print(W("Eq. Reinv. Rate_stable", f"  {r['eq_rr_stable']*100:>10.2f}%    = g_stable / ROE_stable"))
    print(W("Cost of Equity_stable", f"  {r['r_e_stable']*100:>10.2f}%    = rf + beta_stable x ERP"))

    print("\n  -- SCHRITT 3: 10-JAHRES-PROJEKTION (Mio. $) -------------------")
    print(f"  {'J':>2}  {'g_t':>7}  {'Net Income':>12}  {'Eq.RR':>7}  "
          f"{'FCFE':>12}  {'PV(FCFE)':>12}")
    print("  " + "-" * 58)
    for row in r["rows"]:
        print(f"  {row['j']:>2}  {row['g_t']*100:>6.1f}%  "
              f"{row['net_income']:>12,.0f}  {row['rr_t']*100:>6.1f}%  "
              f"{row['fcfe_t']:>12,.0f}  {row['pv']:>12,.0f}")
    print()
    print(W("Summe PV(FCFE) Jahre 1-10", f"${r['pv_fcfe_sum']:>12,.0f} Mio."))

    print("\n  -- SCHRITT 4: TERMINAL VALUE -----------------------------------")
    print(W("Net Income Jahr 11", f"${r['ni_term']:>12,.0f}"))
    print(W("FCFE Jahr 11",       f"${r['fcfe_term']:>12,.0f}  = NI_J11 x (1 - Eq.RR_stable)"))
    print(W("Terminal Value",     f"${r['tv']:>12,.0f}  = FCFE_J11 / (r_E_stable - g_stable)"))
    print(W("PV(Terminal Value)", f"${r['pv_tv']:>12,.0f}  = TV / (1 + r_E)^10"))
    print(W("TV-Anteil am Equity Value", f"  {r['tv_share']*100:>10.1f}%"))

    print("\n  -- SCHRITT 5: EQUITY VALUE -> FAIRER AKTIENKURS ---------------")
    print(W("Summe PV(FCFE)",     f"${r['pv_fcfe_sum']:>12,.0f} Mio."))
    print(W("+ PV(Terminal Value)", f"${r['pv_tv']:>12,.0f} Mio."))
    print(W("= Equity Value",     f"${r['equity_value']:>12,.0f} Mio.  (direkt, kein EV-Umweg)"))
    print(W("/ Shares (Mio.)",    f"  {d['shares']:>12,.1f}"))
    print(line)
    print(W("= Fairer Wert je Aktie", f"${r['fair_value']:>11,.2f}"))
    print(W("  Aktueller Marktpreis", f"${r['price']:>11,.2f}"))
    print(line)
    print(W("  Bewertung",        f"  {bewertung}"))
    print(W("  Abweichung",       f"  {dev*100:>+.2f}%  (${abs_dev:>+,.2f})"))
    print(W("  Empfehlung",       f"  {_empfehlung(dev)}"))
    print(sep)


# ============================================================================
# EINSTIEGSPUNKT
# ============================================================================
def main():
    for path, label in [(SP_ZIP, "SP_ZIP"), (RATIOS_ZIP, "RATIOS_ZIP")]:
        if not os.path.isfile(path):
            print(
                f"FEHLER: ZIP-Datei '{path}' nicht gefunden.\n"
                f"  Lege sie ins aktuelle Verzeichnis oder setze:\n"
                f"  export {label}=/pfad/zur/datei.zip"
            )
            sys.exit(1)

    args = sys.argv[1:]

    target_year = None
    if args and args[-1].isdigit() and len(args[-1]) == 4:
        target_year = int(args.pop())

    query = " ".join(args).strip() or input("Ticker oder Unternehmensname: ").strip()
    if not query:
        print("Keine Eingabe.")
        sys.exit(1)

    if target_year is None:
        year_input = input("Jahr (Enter fuer neuestes): ").strip()
        if year_input.isdigit() and len(year_input) == 4:
            target_year = int(year_input)

    ticker = resolve_ticker(query, SP_ZIP)
    data   = fetch_zip_data(ticker, SP_ZIP, RATIOS_ZIP, target_year)

    # Weiche: Financial -> FCFE, sonst FCFF
    g_hist_check = ((data["revenue_fy"] - data["revenue_py"]) / data["revenue_py"]
                    if data["revenue_py"] else 0)
    ctype = classify_company(data["sector"], g_hist_check, data["ebit"], 0)

    if ctype == "Financial":
        result = run_dcf_fcfe(data)
        print_result_fcfe(data, result)
    else:
        result = run_dcf(data)
        print_result(data, result)


if __name__ == "__main__":
    main()
