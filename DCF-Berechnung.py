"""
DCF-Bewertung nach Damodaran »The Little Book of Valuation«
Repliziert die Excel-Datei Beispiel_DCF_AAPL.xlsx und ergaenzt den
FCFE-Pfad fuer Finanzunternehmen (analog zum JPMorgan-Beispiel im WI-Projekt).

Input  : Ticker ODER Unternehmensname, optional Datum (TT.MM.JJJJ)
Output : Unternehmenstyp, vollstaendiger Rechenweg, Ergebnis
         - nicht-finanziell -> FCFF-Pfad (Enterprise Value -> Equity Value)
         - Sector = Financial -> FCFE-Pfad (direkt Equity Value)
                                 + DDM-Plausibilisierung (Gordon Growth)

STICHTAGSLOGIK:
    Wird ein Datum angegeben (z. B. 21.04.2024), bezieht das Modell ALLES
    so tagesgenau wie die Daten es zulassen auf diesen Stichtag:
      - Aktienkurs & Market Cap : tagesgenau aus den EOD-Kursen.
      - Fundamentaldaten        : TTM (Trailing Twelve Months).
      - Risk-Free Rate          : tagesgenau aus DGS10 (FRED), Quelle:
                                  RiskFreeRate__1960-2026_.xlsx
      - ERP                     : Jahreswert des Stichtag-Jahres, Quelle:
                                  ERP-Excel__1960-2025_.xlsx
                                  (Damodaran, Implied ERP FCFE)

Daten  : Lokale ZIP-Dateien (kein API-Key erforderlich)
           - SP_2026-01-09.zip      -> Profile, IncomeStatement,
                                      CashflowStatement, BalanceSheet, eod_prices
           - ratios_and_metrics.zip -> KeyMetrics (Fallback fuer marketCap)
         Lokale Excel-Dateien:
           - ERP-Excel__1960-2025_.xlsx   (Damodaran histimpl)
           - RiskFreeRate__1960-2026_.xlsx (FRED DGS10, taeglich)

Aufruf:
    python dcf_valuation.py AAPL                 # neuestes Jahr
    python dcf_valuation.py AAPL 21.04.2024      # tagesgenau
    python dcf_valuation.py "Apple" 21.04.2024
    python dcf_valuation.py JPM 30.06.2024       # Financial -> FCFE
    python dcf_valuation.py                      # interaktive Eingabe

Pfade per Umgebungsvariable:
    export SP_ZIP=/pfad/SP_2026-01-09.zip
    export RATIOS_ZIP=/pfad/ratios_and_metrics.zip
    export ERP_EXCEL=/pfad/ERP-Excel__1960-2025_.xlsx
    export RFR_EXCEL=/pfad/RiskFreeRate__1960-2026_.xlsx
"""

import os
import sys
import json
import zipfile
import statistics
from datetime import date, datetime, timedelta

# ============================================================================
# KONFIGURATION
# ============================================================================
SP_ZIP     = os.environ.get("SP_ZIP",     "SP_2026-01-09.zip")
RATIOS_ZIP = os.environ.get("RATIOS_ZIP", "ratios_and_metrics.zip")
ERP_EXCEL  = os.environ.get("ERP_EXCEL",  "ERP-Excel (1960-2025).xlsx")
RFR_EXCEL  = os.environ.get("RFR_EXCEL",  "RiskFreeRate (1960-2026).xlsx")

# --- Fallback-Konstanten (werden verwendet, wenn kein Datum angegeben
#     oder die Excel-Datei nicht geladen werden kann) -------------------
RF_DEFAULT   = 0.0458   # Fallback, falls Datums-Lookup (DGS10) fehlschlaegt
ERP_DEFAULT  = 0.0433   # Damodaran Implied ERP FCFE (Stand 2024)

BETA_STABLE  = 1.0
WD_STABLE    = 0.10
MIN_PEERS_BRANCHE = 5
BRANCHEN_METHODE = "median"
PROJECTION_YEARS = 10

ROC_STABLE_SPREAD = 0.05
ROE_STABLE_SPREAD = 0.05

FINANCIAL_SECTORS = {
    "financial services", "banking", "insurance", "banks",
    "asset management", "capital markets", "financial",
}

_BRANCHEN_CACHE = {}


# ============================================================================
# HISTORISCHE RF & ERP AUS EXCEL
# ============================================================================
_ERP_BY_YEAR: dict = {}
_RF_BY_DATE:  dict = {}
_market_data_loaded = False


def _load_market_data():
    """Laedt rf (taeglich) und ERP (jaehrlich) einmalig aus den Excel-Dateien."""
    global _market_data_loaded
    if _market_data_loaded:
        return
    _load_erp_excel()
    _load_rf_excel()
    _market_data_loaded = True


def _load_erp_excel():
    """
    Liest Damodaran 'Historical Impl Premiums':
      col 0  = Year (int)
      col 15 = Implied ERP (FCFE)
    """
    if not os.path.isfile(ERP_EXCEL):
        print(f"[INFO] ERP-Excel nicht gefunden ({ERP_EXCEL}). Verwende Fallback ERP_DEFAULT.")
        return
    try:
        from openpyxl import load_workbook
        wb = load_workbook(ERP_EXCEL, data_only=True, read_only=True)
        ws = wb["Historical Impl Premiums"]
        count = 0
        for row in ws.iter_rows(min_row=8, values_only=True):
            year = row[0]
            erp  = row[15]   # Spalte P: Implied ERP (FCFE)
            if not isinstance(year, int) or erp is None:
                continue
            _ERP_BY_YEAR[year] = float(erp)
            count += 1
        wb.close()
        print(f"[OK] ERP-Daten geladen: {count} Jahre ({min(_ERP_BY_YEAR)}-{max(_ERP_BY_YEAR)})")
    except Exception as e:
        print(f"[WARNUNG] ERP-Excel Ladefehler: {e}. Verwende Fallback ERP_DEFAULT.")


def _load_rf_excel():
    """
    Liest FRED DGS10 aus Sheet 'Daily':
      col 0 = observation_date
      col 1 = DGS10 in Prozent
    Konvertiert in Dezimalbruch (4.06 -> 0.0406).
    """
    if not os.path.isfile(RFR_EXCEL):
        print(f"[INFO] RFR-Excel nicht gefunden ({RFR_EXCEL}). Verwende Fallback RF_DEFAULT.")
        return
    try:
        from openpyxl import load_workbook
        wb = load_workbook(RFR_EXCEL, data_only=True, read_only=True)
        ws = wb["Daily"]
        count = 0
        for row in ws.iter_rows(min_row=2, values_only=True):
            raw_date, raw_val = row[0], row[1]
            if raw_date is None or raw_val is None:
                continue
            if hasattr(raw_date, "date"):
                iso = raw_date.date().isoformat()
            else:
                iso = str(raw_date)[:10]
            try:
                _RF_BY_DATE[iso] = float(raw_val) / 100.0
                count += 1
            except (ValueError, TypeError):
                continue
        wb.close()
        print(f"[OK] RF-Daten geladen: {count} Handelstage")
    except Exception as e:
        print(f"[WARNUNG] RFR-Excel Ladefehler: {e}. Verwende Fallback RF_DEFAULT.")


def get_rf_erp(datum_iso: str) -> tuple:
    """
    Gibt (rf, erp, rf_quelle, erp_quelle) fuer ein ISO-Datum zurueck.

    rf  : tagesgenau aus DGS10 (forward-fill bis 7 Tage rueckwaerts
          fuer Wochenenden/Feiertage).
    erp : Jahreswert (Implied ERP FCFE) des Jahres, in dem das Datum liegt.

    Falls kein Datum oder keine Daten verfuegbar: Fallback-Konstanten.
    """
    _load_market_data()

    rf, erp = None, None
    rf_quelle, erp_quelle = "", ""

    try:
        dd = date.fromisoformat(datum_iso)
    except (ValueError, TypeError):
        dd = None

    # --- rf tagesgenau mit rueckwaertigem Forward-Fill ----------------
    if dd and _RF_BY_DATE:
        for offset in range(8):
            candidate = (dd - timedelta(days=offset)).isoformat()
            if candidate in _RF_BY_DATE:
                rf = _RF_BY_DATE[candidate]
                rf_quelle = (
                    f"DGS10 {candidate}"
                    + (f" (letzter Handelstag -{offset}d)" if offset > 0 else "")
                )
                break

    if rf is None:
        rf = RF_DEFAULT
        rf_quelle = f"Fallback-Konstante RF_DEFAULT ({RF_DEFAULT*100:.2f}%)"

    # --- ERP jahresweise ----------------------------------------------
    if dd and _ERP_BY_YEAR:
        year = dd.year
        if year in _ERP_BY_YEAR:
            erp = _ERP_BY_YEAR[year]
            erp_quelle = f"Damodaran histimpl, Implied ERP (FCFE) Jahr {year}"
        else:
            # Naechstliegendes verfuegbares Jahr
            avail = sorted(_ERP_BY_YEAR.keys())
            nearest = min(avail, key=lambda y: abs(y - year))
            erp = _ERP_BY_YEAR[nearest]
            erp_quelle = (
                f"Damodaran histimpl Jahr {nearest} "
                f"(naechstes zu {year})"
            )

    if erp is None:
        erp = ERP_DEFAULT
        erp_quelle = f"Fallback-Konstante ERP_DEFAULT ({ERP_DEFAULT*100:.2f}%)"

    return rf, erp, rf_quelle, erp_quelle


# ============================================================================
# DATUMS-HILFSFUNKTIONEN
# ============================================================================
def parse_datum(text: str):
    if text is None:
        return None
    text = text.strip()
    if not text:
        return None
    for fmt in ("%d.%m.%Y", "%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%d-%m-%Y", "%Y.%m.%d"):
        try:
            return datetime.strptime(text, fmt).date().isoformat()
        except ValueError:
            continue
    return None


def _is_datum_arg(arg: str) -> bool:
    return parse_datum(arg) is not None


# ============================================================================
# ZIP-HILFSFUNKTIONEN
# ============================================================================
def _read_json(zip_path: str, entry: str):
    with zipfile.ZipFile(zip_path) as z:
        with z.open(entry) as f:
            return json.load(f)


def _sum_year(records: list, year: int, fields: list) -> dict:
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


def _sum_ttm(records: list, stichtag_iso: str, fields: list) -> dict:
    dated = [r for r in records if r.get("date")]
    eligible = [r for r in dated if r["date"] <= stichtag_iso]
    eligible.sort(key=lambda r: r["date"], reverse=True)
    window = eligible[:4]
    if len(window) < 4:
        return {}
    result = {"date": window[0]["date"], "period": "TTM_calc"}
    for f in fields:
        result[f] = sum(r.get(f) or 0 for r in window)
    result["_used_quarters"] = [r["date"] for r in window]
    result["_end_date"] = window[0]["date"]
    result["calendarYear"] = window[0].get("calendarYear", "")
    return result


def _bs_year(records: list, year: int) -> dict:
    hits = [r for r in records
            if str(r.get("calendarYear", "")) == str(year) and r.get("period") == "Q4"]
    return hits[0] if hits else {}


def _bs_asof(records: list, stichtag_iso: str) -> dict:
    dated = [r for r in records if r.get("date") and r["date"] <= stichtag_iso]
    if not dated:
        return {}
    dated.sort(key=lambda r: r["date"], reverse=True)
    return dated[0]


def _bs_prev_window(records: list, end_date_iso: str) -> dict:
    try:
        end_dd = date.fromisoformat(end_date_iso)
    except ValueError:
        return {}
    schwelle = (end_dd - timedelta(days=360)).isoformat()
    dated = [r for r in records if r.get("date") and r["date"] <= schwelle]
    if not dated:
        return {}
    dated.sort(key=lambda r: r["date"], reverse=True)
    return dated[0]


def _available_years(records: list) -> list:
    from collections import Counter
    counts = Counter(str(r.get("calendarYear", "")) for r in records)
    return sorted([int(y) for y, c in counts.items() if c >= 4], reverse=True)


# ============================================================================
# BRANCHENDURCHSCHNITT FREMDKAPITALQUOTE
# ============================================================================
def branchen_fremdkapitalquote(sector: str, sp_zip: str,
                                methode: str = BRANCHEN_METHODE,
                                prefix: str = "total_sp_data") -> tuple:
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
                    continue
                if (p.get("sector", "") or "").strip().lower() != key:
                    continue
                mcap = p.get("mktCap") or 0
                if mcap <= 0:
                    continue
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
                continue

    if n < MIN_PEERS_BRANCHE:
        result = (None, n)
    elif methode == "aggregiert":
        result = (summe_debt / summe_kap if summe_kap else None, n)
    else:
        result = (statistics.median(einzelquoten), n)

    _BRANCHEN_CACHE[key] = result
    return result


# ============================================================================
# UNTERNEHMENSTYP-KLASSIFIKATION
# ============================================================================
def classify_company(sector: str, g_hist: float, ebit: float, fcff0: float) -> str:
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
    return "Unclassified"


def type_adjustments(company_type: str, wacc: float, rf: float,
                     g_hist: float, roic: float, op_margin: float) -> dict:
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
                "Growth: ROC_stable = MIN(ROIC, WACC+10%).",
                "        WD_stable-Fallback = 5%.",
            ],
        }
    if company_type == "Young Growth":
        return {
            "g_stable_override":   min(rf, g_hist) if g_hist > 0 else rf * 0.5,
            "roc_stable_override": wacc + 0.02,
            "wd_stable_override":  0.05,
            "hinweis": [
                "Young Growth: ROC_stable = WACC+2%.",
                "              WD_stable-Fallback = 5%.",
                "              Hinweis: Negativer FCFF -> TV dominiert Bewertung stark.",
            ],
        }
    if company_type == "Declining":
        return {
            "g_stable_override":   max(0.0, min(rf * 0.5, g_hist)),
            "roc_stable_override": min(roic if roic > 0 else wacc, wacc + 0.02),
            "wd_stable_override":  0.20,
            "hinweis": [
                "Declining: g_stable = MAX(0, MIN(rf/2, g_hist)).",
                "           ROC_stable konservativ, WD_stable-Fallback = 20%.",
            ],
        }
    return {"g_stable_override": None, "roc_stable_override": None,
            "wd_stable_override": None, "hinweis": []}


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
    raise ValueError(f"Kein Ticker fuer '{query}' gefunden.")


# ============================================================================
# DATENABRUF
# ============================================================================
INC_FIELDS = [
    "revenue", "operatingIncome", "interestExpense", "incomeTaxExpense",
    "incomeBeforeTax", "depreciationAndAmortization", "netIncome",
]
CF_FIELDS = [
    "capitalExpenditure", "depreciationAndAmortization", "changeInWorkingCapital",
    "netIncome", "dividendsPaid",
]


def _q4_shares(records: list, year: int) -> float:
    q4 = [r for r in records
          if str(r.get("calendarYear", "")) == str(year)
          and r.get("period") == "Q4"
          and r.get("weightedAverageShsOutDil")]
    return q4[0]["weightedAverageShsOutDil"] if q4 else 0.0


def _shares_asof(records: list, stichtag_iso: str) -> float:
    dated = [r for r in records
             if r.get("date") and r["date"] <= stichtag_iso
             and r.get("weightedAverageShsOutDil")]
    if not dated:
        return 0.0
    dated.sort(key=lambda r: r["date"], reverse=True)
    return dated[0]["weightedAverageShsOutDil"]


def _stichtag_price_and_mktcap(eod_records: list, bs_date: str,
                                shares: float, fallback_price: float) -> tuple:
    if not eod_records or not bs_date:
        return fallback_price, fallback_price * shares / 1_000_000
    by_date = {r["date"]: r["close"] for r in eod_records}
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
    return price, price * shares / 1_000_000


def _price_and_mktcap_on_date(eod_records: list, ziel_datum: str,
                               shares: float, fallback_price: float) -> tuple:
    if not eod_records or not ziel_datum:
        return fallback_price, fallback_price * shares / 1_000_000, ziel_datum
    by_date = {r["date"]: r["close"] for r in eod_records}
    try:
        dd = date.fromisoformat(ziel_datum)
    except ValueError:
        return fallback_price, fallback_price * shares / 1_000_000, ziel_datum
    price = None
    used_date = ziel_datum
    for offset in range(8):
        candidate = (dd - timedelta(days=offset)).isoformat()
        if candidate in by_date:
            price = by_date[candidate]
            used_date = candidate
            break
    if price is None:
        price = fallback_price
    return price, price * shares / 1_000_000, used_date


def fetch_zip_data(ticker: str, sp_zip: str, ratios_zip: str,
                   target_year=None, ziel_datum=None) -> dict:
    """
    Liest alle DCF-Rohdaten (entspricht Tabelle 7.1 im WI-Projekt).

    ------------------------------------------------------------------------
    TABELLE 7.1 - ROHDATEN (alle in Mio. USD, ausser Kurs/Shares/Beta/rf/ERP):

    EINNAHMEN & GEWINNE:
      Revenue FY (n)            -> revenue_fy
      Revenue Vorjahr (n-1)     -> revenue_py        (fuer hist. Umsatzwachstum)
      EBIT / Operating Income   -> ebit
      Interest Expense          -> interest_expense  (fuer ICR)
      Income Tax Expense        -> tax_expense       (fuer Steuersatz t)
      Income Before Tax         -> income_before_tax (fuer Steuersatz t)

    INVESTITIONEN & ABSCHREIBUNGEN:
      CapEx                     -> capex             (Netto-Reinvestition)
      D&A                       -> dna               (Netto-Reinvestition)
      Delta Working Capital     -> delta_wc          (Netto-Reinvestition)

    BILANZ HEUTE (n):
      BV Eigenkapital (n)       -> bv_equity_fy
      Total Debt (n)            -> total_debt_fy
      Cash (n)                  -> cash_fy

    BILANZ VORJAHR (n-1)  ***KRITISCH fuer Invested Capital / ROC***:
      BV Eigenkapital (n-1)     -> bv_equity_py
      Total Debt (n-1)          -> total_debt_py
      Cash (n-1)                -> cash_py
        => Invested Capital = bv_equity_py + total_debt_py - cash_py

    MARKTDATEN:
      Market Cap                -> market_cap        (WACC-Gewichtung)
      Aktienkurs                -> price             (Marktpreisvergleich)
      Diluted Shares            -> shares            (Fairer Wert je Aktie)
      Beta (levered)            -> beta              (Cost of Equity / CAPM)

    NICHT-OPERATIVES VERMOEGEN:
      Short-Term Investments    -> st_invest
      Long-Term Investments     -> lt_invest

    RISIKOPARAMETER (aus Excel via get_rf_erp):
      Risikofreier Zins rf      -> rf
      Equity Risk Premium ERP   -> erp
    ------------------------------------------------------------------------

    Hinweis: rf und ERP werden stichtagsgenau aus den Excel-Dateien geladen.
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

    MM = 1_000_000
    stichtag_modus = ziel_datum is not None

    if stichtag_modus:
        i0 = _sum_ttm(inc_all, ziel_datum, INC_FIELDS)
        if not i0:
            raise ValueError(
                f"Zu wenige Quartalsdaten fuer {ticker} bis {ziel_datum} "
                f"(mind. 4 Quartale <= Stichtag benoetigt)."
            )
        end_date = i0["_end_date"]
        try:
            vorjahr_schwelle = (date.fromisoformat(end_date) - timedelta(days=360)).isoformat()
        except ValueError:
            vorjahr_schwelle = end_date
        i1 = _sum_ttm(inc_all, vorjahr_schwelle, INC_FIELDS) or i0

        c0 = _sum_ttm(cf_all, ziel_datum, CF_FIELDS)
        if not c0:
            raise ValueError(f"Zu wenige Cashflow-Quartale fuer {ticker} bis {ziel_datum}.")

        b0 = _bs_asof(bs_all, ziel_datum)
        b1 = _bs_prev_window(bs_all, end_date) or b0

        fy_label = f"TTM bis {end_date}"
        fy_year_for_funcs = (b0.get("calendarYear") or (end_date[:4] if end_date else avail[0]))

        shares_raw = _shares_asof(inc_all, ziel_datum) or p.get("sharesOutstanding") or 1
        fallback_price = p.get("price") or 0
        price, mkt_cap_raw, used_price_date = _price_and_mktcap_on_date(
            eod_records, ziel_datum, shares_raw, fallback_price
        )
        bs_date = b0.get("date", "")
        ttm_quarters = i0.get("_used_quarters", [])

        # *** STICHTAGSGENAUE rf und ERP aus Excel ***
        rf, erp, rf_quelle, erp_quelle = get_rf_erp(ziel_datum)

    else:
        if target_year is not None:
            if target_year not in avail:
                raise ValueError(
                    f"Jahr {target_year} fuer {ticker} nicht verfuegbar.\n"
                    f"  Verfuegbare Jahre: {avail}"
                )
            fy  = target_year
            pfy = target_year - 1
        else:
            fy  = avail[0]
            pfy = fy - 1

        i0 = _sum_year(inc_all, fy,  INC_FIELDS)
        i1 = _sum_year(inc_all, pfy, INC_FIELDS) or i0
        c0 = _sum_year(cf_all, fy, CF_FIELDS)
        b0 = _bs_year(bs_all, fy)
        b1 = _bs_year(bs_all, pfy) or b0

        fy_label = f"FY {fy}"
        fy_year_for_funcs = fy

        shares_raw = _q4_shares(inc_all, fy) or p.get("sharesOutstanding") or 1
        bs_date = b0.get("date", "")
        fallback_price = p.get("price") or 0
        price, mkt_cap_raw = _stichtag_price_and_mktcap(
            eod_records, bs_date, shares_raw, fallback_price
        )
        used_price_date = bs_date
        ttm_quarters = []

        # Ohne Stichtag: rf/ERP jahrweise aus Excel (Jahresende des FY)
        datum_fuer_rf_erp = f"{fy}-12-31"
        rf, erp, rf_quelle, erp_quelle = get_rf_erp(datum_fuer_rf_erp)

    if not i0 or not c0 or not b0:
        raise ValueError(f"Unvollstaendige Daten fuer {ticker} ({fy_label}).")

    net_income_fy = i0.get("netIncome") or c0.get("netIncome") or 0
    net_income_py = i1.get("netIncome") or 0

    # ------------------------------------------------------------------------
    # Mapping JSON-Felder -> Tabelle-7.1-Variablen (alle in Mio. USD)
    # ------------------------------------------------------------------------
    d = {
        # --- Einnahmen & Gewinne ---
        "revenue_fy"        : i0["revenue"] / MM,            # Revenue FY (n)
        "revenue_py"        : i1["revenue"] / MM,            # Revenue Vorjahr (n-1)
        "ebit"              : i0["operatingIncome"] / MM,    # EBIT / Operating Income
        "interest_expense"  : (abs(i0.get("interestExpense") or 0)
                               or abs(i0.get("interestIncome") or 0)
                               or 1.0) / MM or 1e-9,         # Interest Expense (ICR)
        "tax_expense"       : i0["incomeTaxExpense"] / MM,   # Income Tax Expense
        "income_before_tax" : i0["incomeBeforeTax"] / MM,    # Income Before Tax
        # --- Investitionen & Abschreibungen ---
        "capex"             : abs(c0["capitalExpenditure"]) / MM,            # CapEx
        "dna"               : c0["depreciationAndAmortization"] / MM,        # D&A
        "delta_wc"          : c0.get("changeInWorkingCapital", 0) / MM,      # Delta WC
        # --- Bilanz heute (n) ---
        "bv_equity_fy"      : b0["totalStockholdersEquity"] / MM,   # BV Eigenkapital (n)
        "total_debt_fy"     : b0["totalDebt"] / MM,                 # Total Debt (n)
        "cash_fy"           : b0["cashAndCashEquivalents"] / MM,    # Cash (n)
        # --- Bilanz Vorjahr (n-1) -> KRITISCH fuer Invested Capital / ROC ---
        "bv_equity_py"      : b1["totalStockholdersEquity"] / MM,   # BV Eigenkapital (n-1)
        "total_debt_py"     : b1["totalDebt"] / MM,                 # Total Debt (n-1)
        "cash_py"           : b1["cashAndCashEquivalents"] / MM,    # Cash (n-1)
        # --- Marktdaten ---
        "market_cap"        : mkt_cap_raw,                   # Market Cap
        "price"             : price,                         # Aktienkurs
        "shares"            : shares_raw / MM,               # Diluted Shares
        "beta"              : p.get("beta") or 1.0,          # Beta (levered)
        # --- Risikoparameter (dynamisch aus Excel) ---
        "rf"                : rf,                            # Risikofreier Zins rf
        "erp"               : erp,                           # Equity Risk Premium ERP
        # --- Nicht-operatives Vermoegen ---
        "st_invest"         : (b0.get("shortTermInvestments") or 0) / MM,   # ST Investments
        "lt_invest"         : (b0.get("longTermInvestments")  or 0) / MM,   # LT Investments
        # --- Stabile-Phase-Konstanten ---
        "beta_stable"       : BETA_STABLE,
        "wd_stable"         : WD_STABLE,
        # --- FCFE-spezifische Groessen (Finanzunternehmen) ---
        "net_income_fy"     : net_income_fy / MM,            # Net Income (n)
        "net_income_py"     : net_income_py / MM,            # Net Income (n-1)
        "dividends_paid"    : abs(c0.get("dividendsPaid", 0)) / MM,  # Dividends Paid
        # --- Metadaten ---
        "company"           : p.get("companyName", ticker),
        "sector"            : p.get("sector", ""),
        "ticker"            : ticker,
        "_fy_date"          : bs_date or "?",
        "_fy_year"          : fy_year_for_funcs,
        "_fy_label"         : fy_label,
        "_available_years"  : avail,
        "_sp_zip"           : sp_zip,
        "_stichtag_modus"   : stichtag_modus,
        "_ziel_datum"       : ziel_datum,
        "_kurs_datum"       : used_price_date,
        "_ttm_quarters"     : ttm_quarters,
        # *** Quellen-Dokumentation ***
        "_rf_quelle"        : rf_quelle,
        "_erp_quelle"       : erp_quelle,
    }
    return d


# ============================================================================
# SYNTHETISCHES RATING -> DEFAULT SPREAD
# ============================================================================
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
    for threshold, rating, spread in RATING_TABLE:
        if icr >= threshold:
            return rating, spread
    return "D2/D", 0.1900


def default_spread(icr: float) -> float:
    return synthetic_rating(icr)[1]


# ============================================================================
# DCF-RECHNUNG FCFF
# ============================================================================
def run_dcf(d: dict) -> dict:
    # === SCHRITT 1: Steuersatz & Invested Capital (Vorjahr n-1) ===
    # t = Income Tax Expense / Income Before Tax
    t         = d["tax_expense"] / d["income_before_tax"]
    # Invested Capital (n-1) = BV Equity_py + Total Debt_py - Cash_py
    ic_tm1    = d["bv_equity_py"] + d["total_debt_py"] - d["cash_py"]

    # === SCHRITT 2: After-Tax EBIT & Kapitalrendite ROC ===
    at_ebit   = d["ebit"] * (1 - t)            # EBIT x (1 - t)
    roic      = at_ebit / ic_tm1               # ROC = After-Tax EBIT / IC(n-1)

    # === SCHRITT 3: Netto-Reinvestition & FCFF (Basisjahr) ===
    reinvest  = d["capex"] - d["dna"] + (-d["delta_wc"])   # CapEx - D&A - Delta WC
    rr        = reinvest / at_ebit                          # Reinvestitionsrate
    fcff0     = at_ebit - reinvest                          # FCFF Basis

    # === SCHRITT 4: Wachstum & Kapitalkosten ===
    # Hist. Umsatzwachstum = (Revenue_n - Revenue_n-1) / Revenue_n-1
    g_hist    = (d["revenue_fy"] - d["revenue_py"]) / d["revenue_py"]
    r_e       = d["rf"] + d["beta"] * d["erp"]              # Cost of Equity (CAPM)
    icr       = d["ebit"] / d["interest_expense"]           # ICR = EBIT / Zinsaufwand
    rating, spread = synthetic_rating(icr)                  # Synthetisches Rating
    r_d       = (d["rf"] + spread) * (1 - t)                # Cost of Debt (after-tax)

    # === SCHRITT 5: WACC (marktwertgewichtet) ===
    w_e       = d["market_cap"] / (d["market_cap"] + d["total_debt_fy"])  # EK-Quote
    w_d       = 1 - w_e                                                    # FK-Quote
    wacc      = w_e * r_e + w_d * r_d

    # === Stabile-Phase-Parameter ===
    # g_stable wird auf das FUNDAMENTALE Wachstum verankert (g = RR x ROC),
    # konsistent mit Kapitel 3 (Formel 3.18/3.19) der Arbeit. Nur wenn das
    # fundamentale g negativ ist - oekonomisch unplausibel als ewige Wachstums-
    # rate - wird ersatzweise das historische Umsatzwachstum als Anker genutzt.
    # rf bleibt in beiden Faellen die Obergrenze (identische Logik wie im
    # FCFE-Pfad, vgl. run_dcf_fcfe).
    g_fund      = rr * roic                                  # fundamentales g
    g_anchor    = g_fund if g_fund > 0 else g_hist           # Fallback bei g_fund < 0
    g_stable    = min(d["rf"], g_anchor)                     # Deckelung durch rf
    roc_stable  = min(roic, wacc + ROC_STABLE_SPREAD)
    rr_stable   = g_stable / roc_stable
    r_e_stable  = d["rf"] + d["beta_stable"] * d["erp"]
    non_op      = d["cash_fy"] + d["st_invest"] + d["lt_invest"]   # Nicht-op. Vermoegen
    op_margin   = d["ebit"] / d["revenue_fy"]                      # EBIT-Marge

    company_type = classify_company(d["sector"], g_hist, d["ebit"], fcff0)
    adj = type_adjustments(company_type, wacc, d["rf"], g_hist, roic, op_margin)

    if adj["g_stable_override"] is not None:
        g_stable = adj["g_stable_override"]
    if adj["roc_stable_override"] is not None:
        roc_stable = adj["roc_stable_override"]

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

    # === 10-Jahres-Projektion (lineare Konvergenz) ===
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

    # === Terminal Value ===
    rev_term     = revenue * (1 + g_stable)
    ebit_term    = rev_term * op_margin
    at_ebit_term = ebit_term * (1 - t)
    fcff_term    = at_ebit_term * (1 - rr_stable)
    tv           = fcff_term / (wacc_stable - g_stable) if (wacc_stable - g_stable) != 0 else 0
    pv_tv        = tv / disc

    # === Enterprise Value -> Equity Value -> Fairer Wert ===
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
        "g_fund": g_fund, "g_anchor": g_anchor,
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
# DCF-RECHNUNG FCFE
# ============================================================================
def run_dcf_fcfe(d: dict) -> dict:
    ni        = d["net_income_fy"]
    ni_py     = d["net_income_py"]
    eq_fy     = d["bv_equity_fy"]
    eq_py     = d["bv_equity_py"]
    roe         = ni / eq_py if eq_py else 0
    eq_reinvest = eq_fy - eq_py
    eq_rr       = eq_reinvest / ni if ni else 0
    fcfe0       = ni - eq_reinvest
    g_fund      = eq_rr * roe
    g_hist_ni   = (ni - ni_py) / ni_py if ni_py else 0
    payout      = d["dividends_paid"] / ni if ni else 0
    r_e         = d["rf"] + d["beta"] * d["erp"]
    r_e_stable  = d["rf"] + d["beta_stable"] * d["erp"]
    g_anchor = g_fund if g_fund > 0 else g_hist_ni
    g_stable = min(d["rf"], g_anchor)
    roe_stable = min(roe, r_e_stable + ROE_STABLE_SPREAD)
    eq_rr_stable = g_stable / roe_stable if roe_stable else 0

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

    ni_term   = net_income * (1 + g_stable)
    fcfe_term = ni_term * (1 - eq_rr_stable)
    tv        = fcfe_term / (r_e_stable - g_stable) if (r_e_stable - g_stable) != 0 else 0
    pv_tv     = tv / disc
    equity_value = pv_fcfe_sum + pv_tv
    fair_value   = equity_value / d["shares"]
    deviation    = (fair_value - d["price"]) / d["price"]
    undervalued  = fair_value > d["price"]
    tv_share     = pv_tv / equity_value if equity_value else 0

    hinweis = [
        "Financial -> FCFE-Pfad: Diskontierung mit Cost of Equity, Ergebnis = Equity Value.",
        "Equity Reinvestment = Veraenderung des bilanziellen Eigenkapitals.",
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
# DIVIDEND DISCOUNT MODEL (DDM) - PLAUSIBILISIERUNG FCFE
# ============================================================================
def ddm_plausibilisierung(d: dict, r_fcfe: dict) -> dict:
    """
    Schlankes Gordon-Growth-DDM als Plausibilisierung des FCFE-Ergebnisses.

    Motivation (vgl. WI-Projekt Kap. 8.5/8.6): Der vereinfachte FCFE-Pfad
    approximiert das Equity Reinvestment ueber die Buchwertaenderung des
    Eigenkapitals und erfasst Aktienrueckkaeufe nur unvollstaendig. Das reine
    Dividenden-DDM bildet die Gegenposition: Es beruecksichtigt ausschliesslich
    ausgeschuettete Dividenden und unterschaetzt damit die Wertrueckfuehrung,
    da ein Teil ueber Rueckkaeufe erfolgt. Der oekonomisch belastbare faire
    Wert liegt zwischen beiden Verfahren.

    Hinweis (methodische Grenze): Das schlanke Gordon-Modell unterstellt ab
    Jahr 1 ewiges Wachstum mit g_stable, waehrend der FCFE-Pfad zweiphasig
    laeuft (10 Jahre lineare Konvergenz + Terminal Value). Das DDM dient daher
    bewusst nur als grobe Plausibilisierung, nicht als gleichwertiges
    Zweitmodell.

    Formel (Gordon Growth):
        D1          = Dividends_0 x (1 + g_stable)
        Equity_DDM  = D1 / (Cost of Equity - g_stable)
        Fair_DDM    = Equity_DDM / Shares
    """
    div0      = d["dividends_paid"]          # Dividends Paid (Basisjahr)
    g_stable  = r_fcfe["g_stable"]           # identisch zum FCFE-Pfad
    r_e       = r_fcfe["r_e"]                # Cost of Equity (CAPM)

    spread = r_e - g_stable
    if spread <= 0 or div0 <= 0:
        # Gordon-Modell nur fuer r_e > g_stable und vorhandene Dividende definiert
        return {
            "valid": False,
            "div0": div0, "g_stable": g_stable, "r_e": r_e, "spread": spread,
        }

    div1         = div0 * (1 + g_stable)
    equity_ddm   = div1 / spread
    fair_ddm     = equity_ddm / d["shares"] if d["shares"] else 0

    # Einordnung relativ zum FCFE-Ergebnis
    fair_fcfe    = r_fcfe["fair_value"]
    diff_abs     = fair_fcfe - fair_ddm
    diff_pct     = (diff_abs / fair_ddm) if fair_ddm else 0

    return {
        "valid": True,
        "div0": div0, "div1": div1, "g_stable": g_stable, "r_e": r_e,
        "spread": spread, "equity_ddm": equity_ddm, "fair_ddm": fair_ddm,
        "fair_fcfe": fair_fcfe, "diff_abs": diff_abs, "diff_pct": diff_pct,
        "price": d["price"],
    }


# ============================================================================
# AUSGABE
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


def _print_stichtag_kopf(d: dict):
    if d.get("_stichtag_modus"):
        print(f"  Stichtag       |  {d['_ziel_datum']}")
        print(f"  Kurs-Datum     |  {d['_kurs_datum']}  (verwendeter Handelstag)")
        if d.get("_ttm_quarters"):
            print(f"  TTM-Quartale   |  {', '.join(d['_ttm_quarters'])}")
    else:
        print(f"  Daten          |  {d['_fy_label']}  ({d['_fy_date']})")
    # Neu: rf & ERP Quellenangabe immer ausgeben
    print(f"  rf-Quelle      |  {d.get('_rf_quelle','?')}  -> {d['rf']*100:.4f}%")
    print(f"  ERP-Quelle     |  {d.get('_erp_quelle','?')}  -> {d['erp']*100:.4f}%")


def print_result(d: dict, r: dict):
    sep = "=" * 68
    line = "-" * 68
    dev     = r["deviation"]
    abs_dev = r["fair_value"] - r["price"]
    bewertung = "UNTERBEWERTET" if r["undervalued"] else "UEBERBEWERTET"

    print(sep)
    print(f"  DCF-Bewertung  |  {d['company']} ({d['ticker']})")
    print(f"  Methode        |  Damodaran (FCFF - nicht-finanziell)")
    _print_stichtag_kopf(d)
    print(f"  Unternehmenstyp|  {r['company_type']}")
    print(sep)

    for h in r.get("type_hinweis", []):
        print(f"  {h}")
    if r.get("type_hinweis"):
        print()

    print("\n  -- SCHRITT 1: ROHDATEN (Mio. $) ------------------------------")
    print(W("Revenue (n)",         f"${d['revenue_fy']:>12,.2f}"))
    print(W("Revenue (n-1)",       f"${d['revenue_py']:>12,.2f}"))
    print(W("EBIT",                f"${d['ebit']:>12,.2f}"))
    print(W("Interest Expense",    f"${d['interest_expense']:>12,.2f}"))
    print(W("Income Tax Expense",  f"${d['tax_expense']:>12,.2f}"))
    print(W("Income Before Tax",   f"${d['income_before_tax']:>12,.2f}"))
    print(W("CapEx",               f"${d['capex']:>12,.2f}"))
    print(W("D&A",                 f"${d['dna']:>12,.2f}"))
    print(W("Delta Working Capital", f"${d['delta_wc']:>12,.2f}"))
    print(W("BV Equity (n)",       f"${d['bv_equity_fy']:>12,.2f}"))
    print(W("Total Debt (n)",      f"${d['total_debt_fy']:>12,.2f}"))
    print(W("Cash (n)",            f"${d['cash_fy']:>12,.2f}"))
    print(W("BV Equity (n-1)",     f"${d['bv_equity_py']:>12,.2f}"))
    print(W("Total Debt (n-1)",    f"${d['total_debt_py']:>12,.2f}"))
    print(W("Cash (n-1)",          f"${d['cash_py']:>12,.2f}"))
    print(W("Market Cap",          f"${d['market_cap']:>12,.2f}"))
    print(W("Aktienkurs",          f"${d['price']:>12,.2f}"))
    print(W("Shares (Mio.)",       f"  {d['shares']:>12,.2f}"))
    print(W("Beta",                f"  {d['beta']:>12.2f}"))
    print(W("Risikofreier Zins",   f"  {d['rf']*100:>11.4f}%  [{d.get('_rf_quelle','')}]"))
    print(W("ERP",                 f"  {d['erp']*100:>11.4f}%  [{d.get('_erp_quelle','')}]"))

    print("\n  -- SCHRITT 2: EIGENBERECHNUNGEN --------------------------------")
    print(W("Steuersatz t",        f"  {r['t']*100:>10.2f}%"))
    print(W("Invested Capital (t-1)", f"${r['ic_tm1']:>12,.2f}"))
    print(W("After-Tax EBIT",      f"${r['at_ebit']:>12,.2f}"))
    print(W("ROIC",                f"  {r['roic']*100:>10.2f}%"))
    print(W("Netto-Reinvestition", f"${r['reinvest']:>12,.2f}"))
    print(W("Reinvestitionsrate",  f"  {r['rr']*100:>10.2f}%"))
    print(W("FCFF (Basisjahr)",    f"${r['fcff0']:>12,.2f}"))
    print(W("Hist. Umsatzwachstum", f"  {r['g_hist']*100:>10.2f}%"))
    print(W("g_fundamental (RRxROC)", f"  {r['g_fund']*100:>10.2f}%"))
    print(W("g_anchor (fuer g_stable)", f"  {r['g_anchor']*100:>10.2f}%"))
    print(W("Cost of Equity",      f"  {r['r_e']*100:>10.2f}%"))
    print(W("ICR",                 f"  {r['icr']:>12.2f}"))
    print(W("Synthetisches Rating", f"  {r['rating']:>12}"))
    print(W("Default Spread",      f"  {r['spread']*100:>10.2f}%"))
    print(W("Cost of Debt (at)",   f"  {r['r_d']*100:>10.2f}%"))
    print(W("EK-Quote (w_e)",      f"  {r['w_e']*100:>10.2f}%"))
    print(W("FK-Quote (w_d)",      f"  {r['w_d']*100:>10.2f}%"))
    print(W("WACC",                f"  {r['wacc']*100:>10.2f}%"))
    print()
    print(W("g_stable",            f"  {r['g_stable']*100:>10.2f}%"))
    print(W("ROC_stable",          f"  {r['roc_stable']*100:>10.2f}%"))
    print(W("RR_stable",           f"  {r['rr_stable']*100:>10.2f}%"))
    print(W("Cost of Equity_stable", f"  {r['r_e_stable']*100:>10.2f}%"))
    print(W("FK-Quote_stable",     f"  {r['wd_stable_eff']*100:>10.2f}%  [{r['wd_quelle']}]"))
    print(W("WACC_stable",         f"  {r['wacc_stable']*100:>10.2f}%"))
    print(W("EBIT-Marge",          f"  {r['op_margin']*100:>10.2f}%"))
    print(W("Nicht-op. Vermoegen", f"${r['non_op']:>12,.2f}"))

    print("\n  -- SCHRITT 3: 10-JAHRES-PROJEKTION (Mio. $) -------------------")
    print(f"  {'J':>2}  {'g_t':>7}  {'Revenue':>10}  {'EBIT':>10}  "
          f"{'AT-EBIT':>10}  {'RR':>7}  {'FCFF':>10}  {'PV(FCFF)':>10}")
    print("  " + "-" * 64)
    for row in r["rows"]:
        print(f"  {row['j']:>2}  {row['g_t']*100:>6.2f}%  "
              f"{row['revenue']:>10,.2f}  {row['ebit_t']:>10,.2f}  "
              f"{row['at_ebit_t']:>10,.2f}  {row['rr_t']*100:>6.2f}%  "
              f"{row['fcff_t']:>10,.2f}  {row['pv']:>10,.2f}")
    print()
    print(W("Summe PV(FCFF) Jahre 1-10", f"${r['pv_fcff_sum']:>12,.2f} Mio."))

    print("\n  -- SCHRITT 4: TERMINAL VALUE -----------------------------------")
    print(W("FCFF Jahr 11",       f"${r['fcff_term']:>12,.2f}"))
    print(W("Terminal Value",     f"${r['tv']:>12,.2f}"))
    print(W("PV(Terminal Value)", f"${r['pv_tv']:>12,.2f}"))
    print(W("TV-Anteil am EV",    f"  {r['tv_share']*100:>10.2f}%"))

    print("\n  -- SCHRITT 5: ENTERPRISE VALUE -> FAIRER AKTIENKURS -----------")
    print(W("EV",                 f"${r['ev']:>12,.2f} Mio."))
    print(W("+ Nicht-op. Vermoegen", f"${r['non_op']:>12,.2f} Mio."))
    print(W("- Total Debt",       f"${d['total_debt_fy']:>12,.2f} Mio."))
    print(W("= Equity Value",     f"${r['equity_value']:>12,.2f} Mio."))
    print(W("/ Shares",           f"  {d['shares']:>12,.2f}"))
    print(line)
    print(W("= Fairer Wert je Aktie", f"${r['fair_value']:>11,.2f}"))
    print(W("  Marktpreis",       f"${r['price']:>11,.2f}  ({d['_kurs_datum']})"))
    print(line)
    print(W("  Bewertung",        f"  {'UNTERBEWERTET' if r['undervalued'] else 'UEBERBEWERTET'}"))
    print(W("  Abweichung",       f"  {dev*100:>+.2f}%  (${abs_dev:>+,.2f})"))
    print(W("  Empfehlung",       f"  {_empfehlung(dev)}"))
    print(sep)


def print_result_fcfe(d: dict, r: dict):
    sep = "=" * 68
    line = "-" * 68
    dev     = r["deviation"]
    abs_dev = r["fair_value"] - r["price"]

    print(sep)
    print(f"  DCF-Bewertung  |  {d['company']} ({d['ticker']})")
    print(f"  Methode        |  Damodaran (FCFE - Finanzunternehmen)")
    _print_stichtag_kopf(d)
    print(f"  Unternehmenstyp|  Financial")
    print(sep)

    for h in r.get("type_hinweis", []):
        print(f"  {h}")
    print()

    print("\n  -- SCHRITT 1: ROHDATEN (Mio. $) ------------------------------")
    print(W("Net Income (n)",      f"${d['net_income_fy']:>12,.2f}"))
    print(W("Net Income (n-1)",    f"${d['net_income_py']:>12,.2f}"))
    print(W("BV Equity (n)",       f"${d['bv_equity_fy']:>12,.2f}"))
    print(W("BV Equity (n-1)",     f"${d['bv_equity_py']:>12,.2f}"))
    print(W("Dividends Paid",      f"${d['dividends_paid']:>12,.2f}"))
    print(W("Aktienkurs",          f"${d['price']:>12,.2f}"))
    print(W("Shares (Mio.)",       f"  {d['shares']:>12,.2f}"))
    print(W("Beta",                f"  {d['beta']:>12.2f}"))
    print(W("Risikofreier Zins",   f"  {d['rf']*100:>11.4f}%  [{d.get('_rf_quelle','')}]"))
    print(W("ERP",                 f"  {d['erp']*100:>11.4f}%  [{d.get('_erp_quelle','')}]"))

    print("\n  -- SCHRITT 2: EIGENBERECHNUNGEN --------------------------------")
    print(W("ROE",                 f"  {r['roe']*100:>10.2f}%"))
    print(W("Equity Reinvestment", f"${r['eq_reinvest']:>12,.2f}"))
    print(W("Equity RR",           f"  {r['eq_rr']*100:>10.2f}%"))
    print(W("FCFE (Basis)",        f"${r['fcfe0']:>12,.2f}"))
    print(W("g_fundamental",       f"  {r['g_fund']*100:>10.2f}%"))
    print(W("g_hist (NI)",         f"  {r['g_hist_ni']*100:>10.2f}%"))
    print(W("Payout Ratio",        f"  {r['payout']*100:>10.2f}%"))
    print(W("Cost of Equity r_E",  f"  {r['r_e']*100:>10.2f}%"))
    print()
    print(W("g_stable",            f"  {r['g_stable']*100:>10.2f}%"))
    print(W("ROE_stable",          f"  {r['roe_stable']*100:>10.2f}%"))
    print(W("Eq. RR_stable",       f"  {r['eq_rr_stable']*100:>10.2f}%"))
    print(W("Cost of Equity_stable", f"  {r['r_e_stable']*100:>10.2f}%"))

    print("\n  -- SCHRITT 3: 10-JAHRES-PROJEKTION (Mio. $) -------------------")
    print(f"  {'J':>2}  {'g_t':>7}  {'Net Income':>12}  {'Eq.RR':>7}  "
          f"{'FCFE':>12}  {'PV(FCFE)':>12}")
    print("  " + "-" * 58)
    for row in r["rows"]:
        print(f"  {row['j']:>2}  {row['g_t']*100:>6.2f}%  "
              f"{row['net_income']:>12,.2f}  {row['rr_t']*100:>6.2f}%  "
              f"{row['fcfe_t']:>12,.2f}  {row['pv']:>12,.2f}")
    print()
    print(W("Summe PV(FCFE) Jahre 1-10", f"${r['pv_fcfe_sum']:>12,.2f} Mio."))

    print("\n  -- SCHRITT 4: TERMINAL VALUE -----------------------------------")
    print(W("FCFE Jahr 11",       f"${r['fcfe_term']:>12,.2f}"))
    print(W("Terminal Value",     f"${r['tv']:>12,.2f}"))
    print(W("PV(Terminal Value)", f"${r['pv_tv']:>12,.2f}"))
    print(W("TV-Anteil",          f"  {r['tv_share']*100:>10.2f}%"))

    print("\n  -- SCHRITT 5: EQUITY VALUE -> FAIRER AKTIENKURS ---------------")
    print(W("= Equity Value",     f"${r['equity_value']:>12,.2f} Mio."))
    print(W("/ Shares",           f"  {d['shares']:>12,.2f}"))
    print(line)
    print(W("= Fairer Wert je Aktie", f"${r['fair_value']:>11,.2f}"))
    print(W("  Marktpreis",       f"${r['price']:>11,.2f}  ({d['_kurs_datum']})"))
    print(line)
    print(W("  Bewertung",        f"  {'UNTERBEWERTET' if r['undervalued'] else 'UEBERBEWERTET'}"))
    print(W("  Abweichung",       f"  {dev*100:>+.2f}%  (${abs_dev:>+,.2f})"))
    print(W("  Empfehlung",       f"  {_empfehlung(dev)}"))

    # --- PLAUSIBILISIERUNG: DIVIDEND DISCOUNT MODEL (vgl. Kap. 8.6) ---
    ddm = ddm_plausibilisierung(d, r)
    print("\n  -- PLAUSIBILISIERUNG: DIVIDEND DISCOUNT MODEL ----------------")
    if not ddm["valid"]:
        print(W("DDM", "  nicht anwendbar (Cost of Equity <= g_stable"
                       " oder keine Dividende)"))
    else:
        print(W("Dividends Paid (Basisjahr)", f"${ddm['div0']:>12,.2f}"))
        print(W("Dividende Jahr 1 (x(1+g))",  f"${ddm['div1']:>12,.2f}"))
        print(W("/ (CoE - g_stable)",
                f"  {ddm['r_e']*100:.2f}% - {ddm['g_stable']*100:.2f}%"
                f" = {ddm['spread']*100:.2f}%"))
        print(W("= Equity Value (DDM)",        f"${ddm['equity_ddm']:>12,.2f} Mio."))
        print(W("/ Shares",                    f"  {d['shares']:>12,.2f}"))
        print(line)
        print(W("= Fairer Wert je Aktie (DDM)", f"${ddm['fair_ddm']:>11,.2f}"))
        print(W("  Fairer Wert (FCFE)",         f"${ddm['fair_fcfe']:>11,.2f}"))
    print(sep)


# ============================================================================
# EINSTIEGSPUNKT
# ============================================================================
def main():
    for path, label in [(SP_ZIP, "SP_ZIP"), (RATIOS_ZIP, "RATIOS_ZIP")]:
        if not os.path.isfile(path):
            print(f"FEHLER: ZIP '{path}' nicht gefunden. export {label}=/pfad/datei.zip")
            sys.exit(1)

    args = sys.argv[1:]
    ziel_datum = None
    if args and _is_datum_arg(args[-1]):
        ziel_datum = parse_datum(args.pop())

    query = " ".join(args).strip() or input("Ticker oder Unternehmensname: ").strip()
    if not query:
        print("Keine Eingabe.")
        sys.exit(1)

    if ziel_datum is None:
        datum_input = input("Datum (TT.MM.JJJJ, leer = neuestes Jahr): ").strip()
        ziel_datum = parse_datum(datum_input)

    ticker = resolve_ticker(query, SP_ZIP)
    data   = fetch_zip_data(ticker, SP_ZIP, RATIOS_ZIP,
                            target_year=None, ziel_datum=ziel_datum)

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
