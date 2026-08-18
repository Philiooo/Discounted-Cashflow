"""
DCF-Bewertung nach Damodaran »The Little Book of Valuation«
Repliziert die Excel-Datei Beispiel_DCF_AAPL.xlsx und ergaenzt den
FCFE-Pfad fuer Finanzunternehmen (JPMorgan-Beispiel, WI-Projekt Kap. 8).
FCFE-Methodik: Augmented Dividends (Dividenden + Netto-Aktienrueckkaeufe)
nach Damodaran; Delta-BV-Equity nur noch als Fallback.

AUSGABE-KONVENTION (ueberarbeitet):
    Alle Werte werden einheitlich mit 2 Nachkommastellen dargestellt
    (Betraege in Mio. $, Prozentwerte, Kurse, Faktoren). Intern wird
    weiterhin mit voller Genauigkeit gerechnet; gerundet wird
    ausschliesslich in der Anzeige.

Input  : Ticker ODER Unternehmensname, optional Datum (TT.MM.JJJJ)
Output : Unternehmenstyp, vollstaendiger Rechenweg, Ergebnis
         - nicht-finanziell -> FCFF-Pfad (Enterprise Value -> Equity Value)
         - Sector = Financial -> FCFE-Pfad (direkt Equity Value)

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
RF_DEFAULT   = 0.0458   # 10Y US Treasury (Stand 2024)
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
    # FCFE-Pfad (Augmented Dividends): Aktienrueckkaeufe und -emissionen
    "commonStockRepurchased", "commonStockIssued",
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
    Liest alle DCF-Rohdaten. Neu: rf und ERP werden stichtagsgenau
    aus den Excel-Dateien geladen (get_rf_erp()).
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

    d = {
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
        # *** rf und ERP jetzt dynamisch aus Excel ***
        "rf"                : rf,
        "erp"               : erp,
        "st_invest"         : (b0.get("shortTermInvestments") or 0) / MM,
        "lt_invest"         : (b0.get("longTermInvestments")  or 0) / MM,
        "beta_stable"       : BETA_STABLE,
        "wd_stable"         : WD_STABLE,
        "net_income_fy"     : net_income_fy / MM,
        "net_income_py"     : net_income_py / MM,
        "dividends_paid"    : abs(c0.get("dividendsPaid", 0)) / MM,
        # Netto-Aktienrueckkaeufe = Rueckkaeufe (negativ in FMP) abzueglich
        # Emissionen (positiv in FMP); nur der Netto-Rueckkauf > 0 zaehlt als
        # Kapitalrueckfuehrung an die Eigenkapitalgeber (Augmented Dividends).
        "buybacks_net"      : max(0.0, -((c0.get("commonStockRepurchased") or 0)
                                         + (c0.get("commonStockIssued") or 0))) / MM,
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
# ICR Tabelle (Interest Coverage Ratio) fuer synthetisches Rating und
# Default Spread. Stand 2024 (Damodaran, ratings.html).
RATING_TABLE = [
    (8.50, "Aaa/AAA", 0.0059),
    (6.50, "Aa2/AA",  0.0070),
    (5.50, "A1/A+",   0.0092),
    (4.25, "A2/A",    0.0107),
    (3.00, "A3/A-",   0.0121),
    (2.50, "Baa2/BBB", 0.0147),
    (2.25, "Ba1/BB+", 0.0174),
    (2.00, "Ba2/BB",  0.0221),
    (1.75, "B1/B+",   0.0314),
    (1.50, "B2/B",    0.0361),
    (1.25, "B3/B-",   0.0524),
    (0.80, "Caa/CCC", 0.0851),
    (0.65, "Ca2/CC",  0.1178),
    (0.20, "C2/C",    0.1700),
    (-1e9, "D2/D",    0.2000),
]


def synthetic_rating(icr: float) -> tuple:
    for threshold, rating, spread in RATING_TABLE:
        if icr >= threshold:
            return rating, spread
    return "D2/D", 0.2000


def default_spread(icr: float) -> float:
    return synthetic_rating(icr)[1]


# ============================================================================
# DCF-RECHNUNG FCFF
# ============================================================================
def run_dcf(d: dict) -> dict:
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
    # g_stable wird auf das FUNDAMENTALE Wachstum verankert (g = RR x ROC),
    # konsistent mit Kapitel 3 (Formel 3.18/3.19) und dem FCFE-Pfad. Nur wenn
    # das fundamentale g negativ ist - oekonomisch unplausibel als ewige
    # Wachstumsrate - wird ersatzweise das historische Umsatzwachstum genutzt.
    # rf bleibt in beiden Faellen die Obergrenze.
    g_fund      = rr * roic                                  # fundamentales g
    g_anchor    = g_fund if g_fund > 0 else g_hist           # Fallback bei g_fund < 0
    g_stable    = min(d["rf"], g_anchor)                     # Deckelung durch rf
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

    n           = PROJECTION_YEARS
    revenue     = d["revenue_fy"]
    pv_fcff_sum = 0.0
    disc        = 1.0
    rows        = []

    for j in range(1, n + 1):
        g_t        = g_anchor * (n - j) / n + g_stable * j / n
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

    rev_term     = revenue * (1 + g_stable)
    ebit_term    = rev_term * op_margin
    at_ebit_term = ebit_term * (1 - t)
    fcff_term    = at_ebit_term * (1 - rr_stable)
    tv           = fcff_term / (wacc_stable - g_stable) if (wacc_stable - g_stable) != 0 else 0
    pv_tv        = tv / disc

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
# DCF-RECHNUNG FCFE  (Augmented-Dividends-Ansatz nach Damodaran)
# ============================================================================
def run_dcf_fcfe(d: dict) -> dict:
    """
    FCFE-Pfad fuer Finanzunternehmen.

    Kern der Methodik (Damodaran, The Little Book of Valuation, Kap. 9):
    Der FCFE einer Bank wird nicht ueber die Veraenderung des bilanziellen
    Eigenkapitals approximiert (diese ist durch Aktienrueckkaeufe, OCI und
    Emissionen verzerrt), sondern ueber die tatsaechliche Kapitalrueckfuehrung
    an die Eigenkapitalgeber ("Augmented Dividends"):

        FCFE_0                = Dividenden + Netto-Aktienrueckkaeufe
        Equity Reinvestment   = Net Income - FCFE_0
        Equity Reinv. Rate    = Equity Reinvestment / Net Income
        g_fundamental         = Equity Reinv. Rate x ROE

    Fallback: Liegen keine Rueckkauf-/Dividendendaten vor, wird ersatzweise
    die alte Buchwert-Approximation (Delta BV Equity) verwendet und ein
    Warnhinweis ausgegeben.
    """
    ni        = d["net_income_fy"]
    ni_py     = d["net_income_py"]
    eq_fy     = d["bv_equity_fy"]
    eq_py     = d["bv_equity_py"]
    dividends = d.get("dividends_paid", 0.0)
    buybacks  = d.get("buybacks_net", 0.0)

    roe = ni / eq_py if eq_py else 0

    # --- Equity Reinvestment: cash-basiert, Fallback Buchwert -------------
    payout_cash    = dividends + buybacks
    eq_reinvest_bv = eq_fy - eq_py          # nachrichtlich (alte Methode)
    if payout_cash > 0 and ni > 0:
        eq_reinvest  = ni - payout_cash
        reinv_quelle = "cash-basiert (NI - Dividenden - Netto-Rueckkaeufe)"
        fallback_bv  = False
    else:
        eq_reinvest  = eq_reinvest_bv
        reinv_quelle = "FALLBACK Delta BV Equity (keine Ausschuettungsdaten)"
        fallback_bv  = True

    eq_rr     = eq_reinvest / ni if ni else 0
    fcfe0     = ni - eq_reinvest            # = payout_cash im Normalfall
    g_fund    = eq_rr * roe
    g_hist_ni = (ni - ni_py) / ni_py if ni_py else 0
    payout    = dividends / ni if ni else 0

    r_e         = d["rf"] + d["beta"] * d["erp"]
    r_e_stable  = d["rf"] + d["beta_stable"] * d["erp"]
    g_anchor    = g_fund if g_fund > 0 else g_hist_ni
    g_stable    = min(d["rf"], g_anchor)
    roe_stable  = min(roe, r_e_stable + ROE_STABLE_SPREAD)
    eq_rr_stable = g_stable / roe_stable if roe_stable else 0

    n           = PROJECTION_YEARS
    net_income  = ni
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
        f"Equity Reinvestment: {reinv_quelle}.",
    ]
    if fallback_bv:
        hinweis.append("WARNUNG: Buchwert-Fallback aktiv - Ergebnis nur eingeschraenkt belastbar.")

    return {
        "method": "FCFE",
        "roe": roe, "eq_reinvest": eq_reinvest, "eq_reinvest_bv": eq_reinvest_bv,
        "eq_rr": eq_rr, "fcfe0": fcfe0,
        "dividends": dividends, "buybacks": buybacks, "payout_cash": payout_cash,
        "fallback_bv": fallback_bv,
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
# AUSGABE  (einheitlich 2 Nachkommastellen)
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
    # rf & ERP Quellenangabe immer ausgeben (2 Nachkommastellen)
    print(f"  rf-Quelle      |  {d.get('_rf_quelle','?')}  -> {d['rf']*100:.2f}%")
    print(f"  ERP-Quelle     |  {d.get('_erp_quelle','?')}  -> {d['erp']*100:.2f}%")


def print_result(d: dict, r: dict):
    sep = "=" * 68
    line = "-" * 68
    dev     = r["deviation"]
    abs_dev = r["fair_value"] - r["price"]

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
    print(W("Revenue (Periode)",   f"${d['revenue_fy']:>14,.2f}"))
    print(W("Revenue Vorperiode",  f"${d['revenue_py']:>14,.2f}"))
    print(W("EBIT",                f"${d['ebit']:>14,.2f}"))
    print(W("Interest Expense",    f"${d['interest_expense']:>14,.2f}"))
    print(W("Income Tax Expense",  f"${d['tax_expense']:>14,.2f}"))
    print(W("Income Before Tax",   f"${d['income_before_tax']:>14,.2f}"))
    print(W("CapEx",               f"${d['capex']:>14,.2f}"))
    print(W("D&A",                 f"${d['dna']:>14,.2f}"))
    print(W("Delta Working Capital", f"${d['delta_wc']:>14,.2f}"))
    print(W("BV Equity",           f"${d['bv_equity_fy']:>14,.2f}"))
    print(W("Total Debt",          f"${d['total_debt_fy']:>14,.2f}"))
    print(W("Cash",                f"${d['cash_fy']:>14,.2f}"))
    print(W("Market Cap",          f"${d['market_cap']:>14,.2f}"))
    print(W("Aktienkurs",          f"${d['price']:>14,.2f}"))
    print(W("Shares (Mio.)",       f"  {d['shares']:>14,.2f}"))
    print(W("Beta",                f"  {d['beta']:>14.2f}"))
    print(W("Risikofreier Zins",   f"  {d['rf']*100:>13.2f}%  [{d.get('_rf_quelle','')}]"))
    print(W("ERP",                 f"  {d['erp']*100:>13.2f}%  [{d.get('_erp_quelle','')}]"))

    print("\n  -- SCHRITT 2: EIGENBERECHNUNGEN --------------------------------")
    print(W("Steuersatz t",        f"  {r['t']*100:>12.2f}%"))
    print(W("Invested Capital (t-1)", f"${r['ic_tm1']:>14,.2f}"))
    print(W("After-Tax EBIT",      f"${r['at_ebit']:>14,.2f}"))
    print(W("ROIC",                f"  {r['roic']*100:>12.2f}%"))
    print(W("Netto-Reinvestition", f"${r['reinvest']:>14,.2f}"))
    print(W("Reinvestitionsrate",  f"  {r['rr']*100:>12.2f}%"))
    print(W("FCFF (Basisjahr)",    f"${r['fcff0']:>14,.2f}"))
    print(W("Hist. Umsatzwachstum", f"  {r['g_hist']*100:>12.2f}%"))
    print(W("g_fundamental (RRxROC)", f"  {r['g_fund']*100:>12.2f}%"))
    print(W("g_anchor (fuer g_stable)", f"  {r['g_anchor']*100:>12.2f}%"))
    print(W("Cost of Equity",      f"  {r['r_e']*100:>12.2f}%"))
    print(W("ICR",                 f"  {r['icr']:>14,.2f}"))
    print(W("Synthetisches Rating", f"  {r['rating']:>14}"))
    print(W("Default Spread",      f"  {r['spread']*100:>12.2f}%"))
    print(W("Cost of Debt (at)",   f"  {r['r_d']*100:>12.2f}%"))
    print(W("EK-Quote (w_e)",      f"  {r['w_e']*100:>12.2f}%"))
    print(W("FK-Quote (w_d)",      f"  {r['w_d']*100:>12.2f}%"))
    print(W("WACC",                f"  {r['wacc']*100:>12.2f}%"))
    print()
    print(W("g_stable",            f"  {r['g_stable']*100:>12.2f}%"))
    print(W("ROC_stable",          f"  {r['roc_stable']*100:>12.2f}%"))
    print(W("RR_stable",           f"  {r['rr_stable']*100:>12.2f}%"))
    print(W("Cost of Equity_stable", f"  {r['r_e_stable']*100:>12.2f}%"))
    print(W("FK-Quote_stable",     f"  {r['wd_stable_eff']*100:>12.2f}%  [{r['wd_quelle']}]"))
    print(W("WACC_stable",         f"  {r['wacc_stable']*100:>12.2f}%"))
    print(W("EBIT-Marge",          f"  {r['op_margin']*100:>12.2f}%"))
    print(W("Nicht-op. Vermoegen", f"${r['non_op']:>14,.2f}"))

    print("\n  -- SCHRITT 3: 10-JAHRES-PROJEKTION (Mio. $) -------------------")
    print(f"  {'J':>2}  {'g_t':>7}  {'Revenue':>12}  {'EBIT':>12}  "
          f"{'AT-EBIT':>12}  {'RR':>8}  {'FCFF':>12}  {'PV(FCFF)':>12}")
    print("  " + "-" * 88)
    for row in r["rows"]:
        print(f"  {row['j']:>2}  {row['g_t']*100:>6.2f}%  "
              f"{row['revenue']:>12,.2f}  {row['ebit_t']:>12,.2f}  "
              f"{row['at_ebit_t']:>12,.2f}  {row['rr_t']*100:>7.2f}%  "
              f"{row['fcff_t']:>12,.2f}  {row['pv']:>12,.2f}")
    print()
    print(W("Summe PV(FCFF) Jahre 1-10", f"${r['pv_fcff_sum']:>14,.2f} Mio."))

    print("\n  -- SCHRITT 4: TERMINAL VALUE -----------------------------------")
    print(W("FCFF Jahr 11",       f"${r['fcff_term']:>14,.2f}"))
    print(W("Terminal Value",     f"${r['tv']:>14,.2f}"))
    print(W("PV(Terminal Value)", f"${r['pv_tv']:>14,.2f}"))
    print(W("TV-Anteil am EV",    f"  {r['tv_share']*100:>12.2f}%"))

    print("\n  -- SCHRITT 5: ENTERPRISE VALUE -> FAIRER AKTIENKURS -----------")
    print(W("EV",                 f"${r['ev']:>14,.2f} Mio."))
    print(W("+ Nicht-op. Vermoegen", f"${r['non_op']:>14,.2f} Mio."))
    print(W("- Total Debt",       f"${d['total_debt_fy']:>14,.2f} Mio."))
    print(W("= Equity Value",     f"${r['equity_value']:>14,.2f} Mio."))
    print(W("/ Shares",           f"  {d['shares']:>14,.2f}"))
    print(line)
    print(W("= Fairer Wert je Aktie", f"${r['fair_value']:>13,.2f}"))
    print(W("  Marktpreis",       f"${r['price']:>13,.2f}  ({d['_kurs_datum']})"))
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
    print(W("Net Income",          f"${d['net_income_fy']:>14,.2f}"))
    print(W("Net Income Vorperiode", f"${d['net_income_py']:>14,.2f}"))
    print(W("BV Equity",           f"${d['bv_equity_fy']:>14,.2f}"))
    print(W("BV Equity Vorperiode", f"${d['bv_equity_py']:>14,.2f}"))
    print(W("Dividends Paid",      f"${d['dividends_paid']:>14,.2f}"))
    print(W("Netto-Rueckkaeufe",   f"${d.get('buybacks_net', 0):>14,.2f}"))
    print(W("Aktienkurs",          f"${d['price']:>14,.2f}"))
    print(W("Shares (Mio.)",       f"  {d['shares']:>14,.2f}"))
    print(W("Beta",                f"  {d['beta']:>14.2f}"))
    print(W("Risikofreier Zins",   f"  {d['rf']*100:>13.2f}%  [{d.get('_rf_quelle','')}]"))
    print(W("ERP",                 f"  {d['erp']*100:>13.2f}%  [{d.get('_erp_quelle','')}]"))

    print("\n  -- SCHRITT 2: EIGENBERECHNUNGEN --------------------------------")
    print(W("ROE",                 f"  {r['roe']*100:>12.2f}%"))
    print(W("Kapitalrueckfuehrung", f"${r['payout_cash']:>14,.2f}  (Div. + Rueckkaeufe)"))
    print(W("Equity Reinvestment", f"${r['eq_reinvest']:>14,.2f}"))
    print(W("  nachr.: Delta BV",  f"${r['eq_reinvest_bv']:>14,.2f}  (alte Approximation)"))
    print(W("Equity RR",           f"  {r['eq_rr']*100:>12.2f}%"))
    print(W("FCFE (Basis)",        f"${r['fcfe0']:>14,.2f}"))
    print(W("g_fundamental",       f"  {r['g_fund']*100:>12.2f}%"))
    print(W("g_hist (NI)",         f"  {r['g_hist_ni']*100:>12.2f}%"))
    print(W("Payout Ratio (Div.)", f"  {r['payout']*100:>12.2f}%"))
    print(W("Cost of Equity r_E",  f"  {r['r_e']*100:>12.2f}%"))
    print()
    print(W("g_stable",            f"  {r['g_stable']*100:>12.2f}%"))
    print(W("ROE_stable",          f"  {r['roe_stable']*100:>12.2f}%"))
    print(W("Eq. RR_stable",       f"  {r['eq_rr_stable']*100:>12.2f}%"))
    print(W("Cost of Equity_stable", f"  {r['r_e_stable']*100:>12.2f}%"))

    print("\n  -- SCHRITT 3: 10-JAHRES-PROJEKTION (Mio. $) -------------------")
    print(f"  {'J':>2}  {'g_t':>7}  {'Net Income':>14}  {'Eq.RR':>8}  "
          f"{'FCFE':>14}  {'PV(FCFE)':>14}")
    print("  " + "-" * 68)
    for row in r["rows"]:
        print(f"  {row['j']:>2}  {row['g_t']*100:>6.2f}%  "
              f"{row['net_income']:>14,.2f}  {row['rr_t']*100:>7.2f}%  "
              f"{row['fcfe_t']:>14,.2f}  {row['pv']:>14,.2f}")
    print()
    print(W("Summe PV(FCFE) Jahre 1-10", f"${r['pv_fcfe_sum']:>14,.2f} Mio."))

    print("\n  -- SCHRITT 4: TERMINAL VALUE -----------------------------------")
    print(W("FCFE Jahr 11",       f"${r['fcfe_term']:>14,.2f}"))
    print(W("Terminal Value",     f"${r['tv']:>14,.2f}"))
    print(W("PV(Terminal Value)", f"${r['pv_tv']:>14,.2f}"))
    print(W("TV-Anteil",          f"  {r['tv_share']*100:>12.2f}%"))

    print("\n  -- SCHRITT 5: EQUITY VALUE -> FAIRER AKTIENKURS ---------------")
    print(W("= Equity Value",     f"${r['equity_value']:>14,.2f} Mio."))
    print(W("/ Shares",           f"  {d['shares']:>14,.2f}"))
    print(line)
    print(W("= Fairer Wert je Aktie", f"${r['fair_value']:>13,.2f}"))
    print(W("  Marktpreis",       f"${r['price']:>13,.2f}  ({d['_kurs_datum']})"))
    print(line)
    print(W("  Bewertung",        f"  {'UNTERBEWERTET' if r['undervalued'] else 'UEBERBEWERTET'}"))
    print(W("  Abweichung",       f"  {dev*100:>+.2f}%  (${abs_dev:>+,.2f})"))
    print(W("  Empfehlung",       f"  {_empfehlung(dev)}"))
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
