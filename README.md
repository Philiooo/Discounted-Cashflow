# Unternehmensbewertung mit der DCF-Methode nach Aswath Damodaran

> Automatisiertes DCF-Bewertungsmodell für börsennotierte Unternehmen – entwickelt im Rahmen eines Wirtschaftsinformatik-Projekts an der TH Köln.

---

## Inhalt

- [Projektbeschreibung](#projektbeschreibung)
- [Forschungsfrage](#forschungsfrage)
- [Methodik](#methodik)
  - [DCF-Grundprinzip](#dcf-grundprinzip)
  - [Zentrale Werttreiber](#zentrale-werttreiber)
  - [Bewertungspfade: FCFF und FCFE](#bewertungspfade-fcff-und-fcfe)
  - [Unternehmensklassifikation](#unternehmensklassifikation)
- [Modellarchitektur](#modellarchitektur)
  - [Datenbasis (FMP API)](#datenbasis-fmp-api)
  - [Datenbankstruktur (MongoDB)](#datenbankstruktur-mongodb)
  - [Verarbeitungsprozess](#verarbeitungsprozess)
- [Beispielbewertungen](#beispielbewertungen)
  - [Apple Inc. (FCFF)](#apple-inc-fcff)
  - [JPMorgan Chase & Co. (FCFE)](#jpmorgan-chase--co-fcfe)
- [Grenzen des Modells](#grenzen-des-modells)
- [Technologie-Stack](#technologie-stack)
- [Autor](#autor)

---

## Projektbeschreibung

Dieses Projekt implementiert eine **regelbasierte, automatisierte Unternehmensbewertung** auf Basis der Discounted-Cashflow-Methode (DCF) nach Aswath Damodaran. Der Nutzer gibt lediglich ein Ticker-Symbol ein (z. B. `AAPL`) – das Modell lädt automatisch alle Finanzdaten, berechnet alle Kennzahlen und liefert einen theoretischen fairen Aktienkurs.

Das Modell unterscheidet zwei Bewertungspfade:
- **FCFF** (Free Cashflow to Firm) für nicht-finanzielle Unternehmen → Enterprise Value
- **FCFE** (Free Cashflow to Equity) für Finanzunternehmen (Banken, Versicherer) → direkt Equity Value

---

## Forschungsfrage

> *Wie lässt sich die DCF-Methode nach Damodaran in ein regelbasiertes, automatisiertes Bewertungskonzept überführen, das Unternehmen anhand ihrer Lebenszyklusphase differenziert und so nachvollziehbare intrinsische Unternehmensbewertungen ermöglicht?*

Daraus abgeleitete Teilfragen:
1. Welche Werttreiber und Kennzahlen müssen modelliert werden, um den intrinsischen Wert systematisch abzuleiten?
2. Anhand welcher messbaren Kriterien lässt sich ein Unternehmen automatisiert einer Lebenszyklusphase zuordnen?
3. Wo stößt ein vollständig automatisiertes Modell methodisch und datenseitig an Grenzen?

---

## Methodik

### DCF-Grundprinzip

Der Unternehmenswert ergibt sich als Summe aller diskontierten zukünftigen Free Cashflows zuzüglich des Barwerts des Terminal Value:

```
Enterprise Value = Σ [ FCFF_t / (1 + WACC)^t ]  +  PV(Terminal Value)
```

Der **Terminal Value** fasst alle Cashflows nach dem expliziten Prognosezeitraum (10 Jahre) als ewige Rente zusammen:

```
Terminal Value = FCFF_(n+1) / (WACC_stable − g_stable)
```

### Zentrale Werttreiber

| Werttreiber | Kennzahl | Bedeutung |
|-------------|----------|-----------|
| **Wachstum** | Umsatzwachstum, fundamentales g | Treiber zukünftiger Cashflows |
| **Profitabilität** | EBIT-Marge, After-Tax EBIT | Effizienz der Geschäftstätigkeit |
| **Reinvestition** | CapEx − D&A + ΔWC, Reinvestitionsrate | Kapital für zukünftiges Wachstum |
| **Risiko** | WACC, Beta, ERP | Diskontierungssatz |

Wert entsteht nur, wenn gilt: **ROC > WACC** (Kapitalrendite über Kapitalkosten).

### Bewertungspfade: FCFF und FCFE

| | FCFF (nicht-finanziell) | FCFE (Financial) |
|---|---|---|
| Ausgangsgröße | EBIT | Net Income |
| Cashflow | After-Tax EBIT × (1 − Reinvestitionsrate) | Net Income − Equity Reinvestment |
| Diskontsatz | WACC | Cost of Equity |
| Ergebnis | Enterprise Value → Equity Value | direkt Equity Value |

**FCFF-Formel:**
```
FCFF = After-Tax EBIT × (1 − Reinvestitionsrate)
After-Tax EBIT = EBIT × (1 − Steuersatz)
Netto-Reinvestition = CapEx − D&A + ΔWorking Capital
```

**FCFE-Formel:**
```
FCFE = Net Income − Equity Reinvestment
Equity Reinvestment = BV Equity_t − BV Equity_(t-1)
```

**WACC (Kapitalkosten):**
```
WACC = w_E × Cost of Equity + w_D × Cost of Debt × (1 − t)
Cost of Equity = r_f + β × ERP   [CAPM]
Cost of Debt = (r_f + Default Spread) × (1 − t)
```

**Synthetisches Rating** (nach Damodaran ICR-Tabelle):

| ICR (EBIT / Zinsaufwand) | Rating | Default Spread |
|--------------------------|--------|---------------|
| ≥ 8,50 | AAA | 0,60 % |
| 6,50 – 8,50 | AA | 0,80 % |
| 5,50 – 6,50 | A+ | 1,00 % |
| 4,25 – 5,50 | A | 1,20 % |
| 3,00 – 4,25 | A− | 1,50 % |
| 2,50 – 3,00 | BBB | 2,00 % |
| 2,00 – 2,50 | BB | 2,50 % |
| < 1,25 | CCC/D | 12,00 % |

**Stabile Phase (Terminal Value):**
```
g_stable      = MIN(Risk-Free Rate, g_fundamental)
ROC_stable    = MIN(ROC_historisch, WACC + 5 %)
RR_stable     = g_stable / ROC_stable
Beta_stable   = 1,0   [Konvergenz zum Markt]
WD_stable     = Branchen-Median [Debt / (Market Cap + Debt)]
```

### Unternehmensklassifikation

Das Modell ordnet jedes Unternehmen automatisch per IF-Logik einem Typ zu:

| Typ | Bedingung | Bewertungspfad | Beispiel |
|-----|-----------|----------------|---------|
| **Young Growth** | Rev. Growth > 20 % AND EBIT < 0 | FCFF | Rivian |
| **Growth** | Rev. Growth > 10 % AND EBIT > 0 | FCFF | NVIDIA |
| **Mature** | 0 % ≤ Rev. Growth ≤ 10 % AND FCFF > 0 | FCFF | Apple |
| **Declining** | Rev. Growth < 0 % | FCFF | Intel |
| **Financial** | Sector = Financial | **FCFE** | JPMorgan |
| Cyclical | *(nicht implementiert)* | – | BMW |

> **Validierung:** Die Klassifikationslogik wurde an Microsoft, NVIDIA, Rivian und Intel (FY2024) überprüft – alle vier wurden korrekt eingestuft.

---

## Modellarchitektur

### Datenbasis (FMP API)

Alle Rohdaten werden vollständig über die **Financial Modeling Prep API** bezogen:

| Datenkategorie | Quelle | Felder |
|---------------|--------|--------|
| GuV | `/income-statement` | Revenue, EBIT, Tax, Interest Expense, D&A |
| Bilanz | `/balance-sheet-statement` | BV Equity, Total Debt, Cash, Investments |
| Cashflow | `/cash-flow-statement` | CapEx, ΔWorking Capital, Net Income, Dividends |
| Marktdaten | `/search-exchange-variants` | Market Cap, Aktienkurs, Beta |
| Kapitalkosten | `/custom-levered-discounted-cash-flow` | Risk-Free Rate, ERP |

> `rf` und `ERP` werden **stichtagsgenau** aus hinterlegten Excel-Dateien (Damodaran) geladen – nicht pauschal.

### Datenbankstruktur (MongoDB)

Datenbank: `dcf_valuation_db` – aufgeteilt in vier Collections:

```
dcf_valuation_db
├── companies          # Stammdaten: Ticker, Name, Sector, Timestamps
├── raw_data           # Rohdaten direkt von FMP (unveränderlich)
├── computed_inputs    # Berechnete Kennzahlen (FCFF- & FCFE-Pfad)
└── dcf_results        # Bewertungsergebnisse (append-only, mit Timestamp)
```

**Designprinzipien:**
- Rohdaten und berechnete Größen sind **strikt getrennt**
- Ergebnisse werden **niemals überschrieben** → automatischer Verlauf
- Ticker-Symbol als **gemeinsamer Referenzschlüssel**

### Verarbeitungsprozess

```
Eingabe: Ticker-Symbol (z. B. "AAPL")
        │
        ▼
Phase 1 │ Datenabruf via FMP API → raw_data
        │ (bei Financial: FCFE-Flag gesetzt)
        ▼
Phase 2 │ Eigenberechnungen in definierter Reihenfolge:
        │ IC → ROC → RR → g → ICR → Spread → WACC → Klassifikation
        │ → computed_inputs
        ▼
Phase 3 │ DCF-Analyse:
        │ FCFF- oder FCFE-Pfad je nach Unternehmenstyp
        │ → Projektion (10 Jahre) → Terminal Value → Equity Value
        │ → dcf_results (neues Dokument mit Timestamp)
        ▼
Ausgabe: Fairer Aktienkurs + Marktpreisvergleich + Empfehlung
```

---

## Beispielbewertungen

### Apple Inc. (FCFF)

**Rohdaten FY2024** (in Mio. USD, Stichtag 28.09.2024):

| Kennzahl | Wert |
|----------|------|
| Revenue | 391.035 |
| EBIT | 123.216 |
| CapEx | 9.447 |
| D&A | 11.445 |
| ΔWorking Capital | +3.651 (Freisetzung) |
| Total Debt | 119.059 |
| Market Cap | 3.456.028 |
| Beta | 1,093 |
| Risk-Free Rate | 3,75 % |
| ERP | 4,53 % |

**Berechnete Kennzahlen:**

| Kennzahl | Ergebnis |
|----------|---------|
| Steuersatz | 24,09 % |
| After-Tax EBIT | 93.532 |
| ROC | 59,91 % |
| Netto-Reinvestition | −5.649 |
| Reinvestitionsrate | −6,04 % |
| FCFF (Basis) | 99.181 |
| WACC | 8,52 % |
| g_stable | 2,02 % |
| ROC_stable | 13,52 % |
| WACC_stable | 7,78 % |

**Projektion & Ergebnis:**

| | J1 | J5 | J10 | Terminal |
|--|-----|-----|------|---------|
| FCFF (Mio. USD) | 99.183 | 99.183 | 98.768 | 97.169 |
| PV(FCFF) | 91.398 | 65.633 | 42.908 | — |

| Schritt | Wert (Mio. USD) |
|---------|----------------|
| Σ PV(FCFF) J1–J10 | 646.516 |
| + PV(Terminal Value) | 745.698 |
| = Enterprise Value | 1.392.214 |
| + Nicht-op. Vermögen | 156.650 |
| − Total Debt | 119.059 |
| = Equity Value | 1.429.805 |
| ÷ Diluted Shares | 15.242,90 Mio. |
| **= Fairer Wert je Aktie** | **93,80 $** |
| Marktpreis | 227,79 $ |
| Abweichung | −58,82 % |
| **Empfehlung** | **Nein – deutlich überbewertet** |

**Vergleich QUALCOMM (QCOM, FY2024):**

| | Apple (AAPL) | QUALCOMM (QCOM) |
|--|---|---|
| Fairer Wert | 93,80 $ | 194,98 $ |
| Marktpreis | 227,79 $ | 192,70 $ |
| Abweichung | −58,82 % | +13,32 % |
| Empfehlung | Nicht kaufen | **Kaufen** |

---

### JPMorgan Chase & Co. (FCFE)

**Rohdaten FY2024** (Stichtag 31.12.2024):

| Kennzahl | Wert |
|----------|------|
| Net Income | 58.471 Mio. USD |
| BV Equity FY2024 | 344.758 Mio. USD |
| BV Equity FY2023 | 327.878 Mio. USD |
| Beta | 1,066 |
| Risk-Free Rate | 4,57 % |
| ERP | 4,53 % |
| Diluted Shares | 2.842,40 Mio. |

**Berechnete Kennzahlen:**

| Kennzahl | Ergebnis |
|----------|---------|
| ROE | 17,83 % |
| Equity Reinvestment | 16.880 Mio. USD |
| Equity Reinvestment Rate | 28,87 % |
| FCFE (Basis) | 41.591 Mio. USD |
| Cost of Equity | 9,40 % |
| g_stable | 4,57 % |
| ROE_stable | 14,10 % |

**Ergebnis:**

| Schritt | Wert |
|---------|------|
| Σ PV(FCFE) J1–J10 | 324.407 Mio. USD |
| + PV(Terminal Value) | 595.456 Mio. USD |
| = Equity Value | 919.863 Mio. USD |
| **= Fairer Wert je Aktie** | **323,62 $** |
| Marktpreis | 239,71 $ |
| Abweichung | +35,01 % |
| **Empfehlung** | **Kaufen – unterbewertet** |

---

## Grenzen des Modells

### Terminal Value Sensitivität
Der TV macht 54–65 % des Gesamtwertes aus. Kleine Parameteränderungen wirken sich stark aus:

| WACC \ g_stable | 1,02 % | 2,02 % | 3,02 % |
|-----------------|--------|--------|--------|
| 7,52 % | ~138 $ | ~151 $ | **166 $** |
| **8,52 %** | ~130 $ | **94 $** *(Basis)* | ~156 $ |
| 9,52 % | ~121 $ | ~132 $ | ~146 $ |

*Selbst im optimistischsten Szenario (166 $) bleibt Apple unter dem Marktpreis (228 $).*

### Weitere bekannte Limitationen

| Limitation | Beschreibung |
|-----------|-------------|
| **Datenbindung** | Alle Daten von FMP – Fehler oder Lücken fließen ungefiltert ein |
| **Einmaleffekte** | Akquisitionen, Sonderabschreibungen werden nicht bereinigt |
| **Narrative** | Qualitative Investment Story kann nicht automatisiert werden |
| **Cyclical** | Zyklische Unternehmen nicht implementiert (Normalisierung nicht automatisierbar) |
| **ERP** | Einheitlich US-ERP; länderspezifische Anpassung geplant |
| **Bankbewertung** | Vereinfachtes FCFE; Aktienrückkäufe unterschätzt; Excess-Return-Modell geplant |

---

## Technologie-Stack

| Komponente | Technologie |
|-----------|-------------|
| Sprache | Python 3 |
| Datenbank | MongoDB (`dcf_valuation_db`) |
| Datenquelle | Financial Modeling Prep API (FMP) |
| Kapitalkosten | Damodaran ERP/rf-Tabellen (Excel, stichtagsgenau) |
| Bewertungslogik | DCF nach Damodaran – *The Little Book of Valuation* |

---

## Ausblick

Diese Arbeit bildet das **konzeptionelle Fundament** eines dreistufigen Projekts:

1. **WI-Projekt** *(abgeschlossen)* – Theorie, Klassifikationslogik, Datenbankdesign, Methodenkritik
2. **Praxisprojekt** *(folgt)* – Technische Implementierung der Python-Skripte und MongoDB-Anbindung
3. **Bachelorarbeit** *(folgt)* – Evaluation des Modells an einer breiteren S&P-500-Stichprobe

---

## Literatur

- Damodaran, A. (2024). *The Little Book of Valuation*
- Damodaran, A. (2017). *Narrative and Numbers*
- Damodaran, A. (2025). *Investment Valuation*
- Koller, T. et al. (2020). *Valuation: Measuring and Managing the Value of Companies*
- Brealey, R. et al. (2020). *Principles of Corporate Finance*
- Penman, S. (2013). *Financial Statement Analysis and Security Valuation*
- Financial Modeling Prep API: [financialmodelingprep.com](https://financialmodelingprep.com)

---

## Autor

**Philipp Eichner** – Student Wirtschaftsinformatik

