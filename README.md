# Unternehmensbewertung mit der DCF-Methode nach Aswath Damodaran  

> Regelbasiertes DCF-Bewertungsmodell für börsennotierte Unternehmen – entwickelt im Rahmen eines Wirtschaftsinformatik-Projekts an der TH Köln.  

---  

## Inhalt  

- [Projektbeschreibung](#projektbeschreibung)  
- [Status](#status)  
- [Forschungsfrage](#forschungsfrage)  
- [Methodik](#methodik)  
  - [DCF-Grundprinzip](#dcf-grundprinzip)  
  - [Zentrale Werttreiber](#zentrale-werttreiber)  
  - [Bewertungspfade: FCFF und FCFE](#bewertungspfade-fcff-und-fcfe)  
  - [Unternehmensklassifikation](#unternehmensklassifikation)  
- [Modellarchitektur](#modellarchitektur)  
  - [Datenbasis](#datenbasis)  
  - [Datenbankentwurf (MongoDB)](#datenbankentwurf-mongodb)  
  - [Verarbeitungsprozess](#verarbeitungsprozess)  
- [Nutzung des Prototyps](#nutzung-des-prototyps)  
- [Beispielbewertungen](#beispielbewertungen)  
  - [Apple Inc. (FCFF)](#apple-inc-fcff)  
  - [JPMorgan Chase & Co. (FCFE)](#jpmorgan-chase--co-fcfe)  
- [Stichprobe: 28 Unternehmen des S&P 500](#stichprobe-28-unternehmen-des-sp-500)  
- [Grenzen des Modells](#grenzen-des-modells)  
- [Technologie-Stack](#technologie-stack)  
- [Ausblick](#ausblick)  
- [Literatur](#literatur)  
- [Autor](#autor)  
 
---  
 
## Projektbeschreibung    

Dieses Projekt entwickelt eine **regelbasierte, automatisierte Unternehmensbewertung** auf Basis der Discounted-Cashflow-Methode nach Aswath Damodaran. Eingabe sind ein Ticker-Symbol und ein Bewertungsstichtag; das   Modell lädt die benötigten Finanzdaten, leitet sämtliche Kennzahlen ab und gibt einen intrinsischen Wert je Aktie samt vollständigem Rechenweg aus.  

Kern des Ansatzes ist die **Nachvollziehbarkeit**: Jede Annahme ist offengelegt, jeder Zwischenschritt reproduzierbar. Das unterscheidet das Modell von kommerziellen DCF-Endpunkten, die einen Wert ohne Angabe ihrer  Parametrisierung liefern.  

Das Modell unterscheidet zwei Bewertungspfade:  

- **FCFF** (Free Cashflow to Firm) für nicht-finanzielle Unternehmen → Enterprise Value → Equity Value  
- **FCFE** (Free Cashflow to Equity) für Finanzunternehmen → direkt Equity Value  
 
---  

## Status  

| Komponente | Stand |  
|---|---|  
| Bewertungslogik FCFF & FCFE | implementiert und lauffähig |  
| Klassifikationslogik (IF-Regeln) | implementiert |  
| Typspezifische Parameteranpassungen | implementiert, Kalibrierung nicht validiert |  
| Datenhaltung | **lokale ZIP-/Excel-Auszüge**, keine Live-API-Anbindung |  
| MongoDB-Persistenz | **konzipiert, nicht implementiert** |  

Der Prototyp arbeitet bewusst auf lokalen Datenauszügen – ein API-Key wird nicht benötigt. Die in dieser Dokumentation beschriebene Datenbankarchitektur ist Gegenstand des Praxisprojekts.  

---  

## Forschungsfrage  

> *Wie lässt sich die DCF-Methode nach Damodaran in ein regelbasiertes, automatisiertes Bewertungskonzept überführen, das Unternehmen anhand ihrer Lebenszyklusphase differenziert und so nachvollziehbare intrinsische Unternehmensbewertungen ermöglicht?*  

Teilfragen:  

1. Welche Werttreiber und Kennzahlen müssen modelliert werden, um den intrinsischen Wert systematisch abzuleiten?  
2. Anhand welcher messbaren Kriterien lässt sich ein Unternehmen automatisiert einer Lebenszyklusphase zuordnen?  
3. Wo stößt ein vollständig automatisiertes Modell methodisch und datenseitig an Grenzen?  

---  

## Methodik  

### DCF-Grundprinzip  

Der Unternehmenswert ergibt sich als Summe aller diskontierten künftigen Free Cashflows zuzüglich des Barwerts des Terminal Value:  

```  
Enterprise Value = Σ [ FCFF_t / (1 + WACC)^t ]  +  PV(Terminal Value)  
```  

Der Terminal Value fasst alle Cashflows nach dem expliziten Prognosezeitraum von zehn Jahren als ewige Rente zusammen:  

```  
Terminal Value = FCFF_(n+1) / (WACC_stable − g_stable)  
```  

### Zentrale Werttreiber  

| Werttreiber | Kennzahl | Bedeutung |  
|---|---|---|  
| Wachstum | Umsatzwachstum, fundamentales g | Treiber künftiger Cashflows |  
| Profitabilität | EBIT-Marge, After-Tax EBIT | Effizienz der Geschäftstätigkeit |  
| Reinvestition | CapEx − D&A + ΔWC, Reinvestitionsrate | Kapital für künftiges Wachstum |  
| Risiko | WACC, Beta, ERP | Diskontierungssatz |  

Wert entsteht nur, wenn **ROC > WACC** gilt. Wachstum ohne Überrendite ist wertneutral.  

### Bewertungspfade: FCFF und FCFE  

| | FCFF (nicht-finanziell) | FCFE (Financial) |  
|---|---|---|  
| Ausgangsgröße | EBIT | Net Income |  
| Cashflow | After-Tax EBIT × (1 − Reinvestitionsrate) | Net Income − Equity Reinvestment |  
| Diskontsatz | WACC | Cost of Equity |  
| Ergebnis | Enterprise Value → Equity Value | direkt Equity Value |  

**FCFF-Pfad:**  

```  
After-Tax EBIT       = EBIT × (1 − Steuersatz)  
Netto-Reinvestition  = CapEx − D&A + ΔWorking Capital  
Reinvestitionsrate   = Netto-Reinvestition / After-Tax EBIT  
FCFF                 = After-Tax EBIT × (1 − Reinvestitionsrate)  
```  

**FCFE-Pfad (Augmented Dividends):**  

```  
Kapitalrückführung   = Dividenden + Netto-Aktienrückkäufe  
Equity Reinvestment  = Net Income − Kapitalrückführung  
FCFE                 = Net Income − Equity Reinvestment  
```  

Die Buchwertveränderung des Eigenkapitals dient nur noch als **Fallback**, falls keine Ausschüttungsdaten vorliegen. Sie wurde als primäre Definition verworfen, weil sie Aktienrückkäufe als Kapitaleinbehalt   fehlinterpretiert – bei JPMorgan hätte das die Reinvestition um rund 69 % überschätzt.  

**Kapitalkosten:**  
 
```  
WACC          = w_E × Cost of Equity + w_D × Cost of Debt (nach Steuern)  
Cost of Equity = r_f + β × ERP                              [CAPM]  
Cost of Debt   = (r_f + Default Spread) × (1 − Steuersatz)  
```  

**Synthetisches Rating** (Damodaran ICR-Tabelle, Large Cap, Stand 2024):  

| ICR (EBIT / Zinsaufwand) | Rating | Default Spread |  
|---|---|---|  
| ≥ 8,50 | AAA | 0,59 % |  
| 6,50 – 8,49 | AA | 0,70 % |  
| 5,50 – 6,49 | A+ | 0,92 % |  
| 4,25 – 5,49 | A | 1,07 % |  
| 3,00 – 4,24 | A− | 1,21 % |  
| 2,50 – 2,99 | BBB | 1,47 % |  
| 2,25 – 2,49 | BB+ | 1,74 % |  
| 2,00 – 2,24 | BB | 2,21 % |  
| 1,75 – 1,99 | B+ | 3,14 % |  
| 1,50 – 1,74 | B | 3,61 % |  
| 1,25 – 1,49 | B− | 5,24 % |  
| 0,80 – 1,24 | CCC | 8,51 % |  
| 0,65 – 0,79 | CC | 11,78 % |  
| 0,20 – 0,64 | C | 17,00 % |  
| < 0,20 | D | 20,00 % |  

Bei fehlendem Zinsaufwand greift eine zweistufige Ersatzregel (Zinsertrag, hilfsweise technischer Mindestwert), die rechnerisch die höchste Bonitätsstufe ergibt.  

**Stabile Phase (Terminal Value):**  
 
```  
g_anchor      = fundamentales g, falls positiv – sonst historisches Wachstum  
g_stable      = MIN(Risk-Free Rate, g_anchor)  
ROC_stable    = MIN(ROC, WACC + 5 %)  
RR_stable     = g_stable / ROC_stable  
Beta_stable   = 1,0                        [Konvergenz zum Markt]  
WD_stable     = Median der Sektor-Peers [Debt / (Market Cap + Debt)]  
```  

Wachstums- und Reinvestitionsrate konvergieren über die zehn Prognosejahre linear von den Basisjahreswerten auf ihre stabilen Endwerte.  

### Unternehmensklassifikation  

Das Modell ordnet jedes Unternehmen automatisch per IF-Logik zu. Geprüft wird in der Reihenfolge Financial → Young Growth → Growth → Declining → Mature; greift keine Regel, wird der Default-Typ vergeben.  
 
| Typ | Bedingung | Pfad | Beispiel |  
|---|---|---|---|  
| **Financial** | Sector ∈ {Financial Services, Banking, Insurance, …} | **FCFE** | JPMorgan |  
| **Young Growth** | Rev. Growth > 20 % AND EBIT < 0 | FCFF | DoorDash |  
| **Growth** | Rev. Growth > 10 % AND EBIT > 0 | FCFF | NVIDIA |  
| **Declining** | Rev. Growth < 0 % | FCFF | Intel |  
| **Mature** | 0 % ≤ Rev. Growth ≤ 10 % AND FCFF > 0 | FCFF | Apple |  
| **Unclassified** | keine Regel greift | FCFF (Standard) | – |  
| Cyclical | *nicht umgesetzt* | – | BMW |  

Über die Pfadwahl hinaus setzt das Modell für Growth-, Young-Growth- und Declining-Unternehmen abweichende stabile Parameter (ROC-Deckelung, g_stable, Fremdkapitalquote). Die Kalibrierung dieser Anpassungen ist noch nicht validiert.  

> **Zur Validierung:** Die Klassifikation wurde an Microsoft, NVIDIA, DoorDash, Apple und Intel geprüft. Das ist ein Plausibilitätstest gegen die eigene Erwartung, keine unabhängige Validierung – für die Lebenszyklusklassifikation existiert kein externer Goldstandard.  

---  

## Modellarchitektur  

### Datenbasis   

Der Prototyp arbeitet auf **lokalen Datenauszügen**, nicht über einen Live-API-Zugriff:  

| Datei | Inhalt |  
|---|---|  
| `SP_2026-01-09.zip` | Profile, Income Statement, Cashflow Statement, Balance Sheet, EOD-Kurse |  
| `ratios_and_metrics.zip` | Key Metrics (Fallback für Market Cap) |  
| `ERP-Excel__1960-2025_.xlsx` | Implied ERP (FCFE) nach Damodaran |  
| `RiskFreeRate__1960-2026_.xlsx` | FRED DGS10, tagesgenau |  

Ursprüngliche Quelle der Fundamentaldaten ist die **Financial Modeling Prep API**. Risikofreier Zins und Equity Risk Premium werden **stichtagsgenau** zugeordnet, nicht pauschal gesetzt.  

Wird ein Bewertungsstichtag angegeben, bezieht das Modell alles so tagesgenau wie möglich darauf: Kurs und Market Cap aus den EOD-Daten, Fundamentaldaten als Trailing Twelve Months, den risikofreien Zins aus der Tageszeitreihe.  

### Datenbankentwurf (MongoDB)  

Datenbank `dcf_valuation_db`, vier Collections:  

```  
dcf_valuation_db  
├── companies          # Stammdaten: Ticker, Name, Sector, Zeitstempel  
├── raw_data           # Rohdaten unverändert, wie bezogen  
├── computed_inputs    # Berechnete Kennzahlen (FCFF- & FCFE-Pfad)  
└── dcf_results        # Bewertungsergebnisse (append-only, mit Zeitstempel)  
```  

Designprinzipien: Rohdaten und berechnete Größen sind strikt getrennt, Ergebnisse werden nie überschrieben, das Ticker-Symbol dient als gemeinsamer Referenzschlüssel. Da MongoDB keine Fremdschlüssel erzwingt, wird die Konsistenz anwendungsseitig über Zeitstempel und Modellversion sichergestellt.  

> Dieser Entwurf ist **noch nicht implementiert**. Der Prototyp gibt Ergebnisse auf der Konsole aus.  

### Verarbeitungsprozess  
 
```  
Eingabe: Ticker-Symbol + Stichtag  
        │  
        ▼  
Phase 1 │ Datenabruf → raw_data  
        │ Sektorprüfung entscheidet über den Bewertungspfad  
        ▼  
Phase 2 │ Eigenberechnungen in definierter Reihenfolge:  
        │ IC → ROC → RR → g → ICR → Spread → WACC → Klassifikation  
        │ → computed_inputs  
        ▼  
Phase 3 │ DCF-Analyse:  
        │ Projektion (10 Jahre) → Terminal Value → Equity Value  
        │ → dcf_results  
        ▼  
Ausgabe: Fairer Wert je Aktie + Marktpreisvergleich + Bewertungsindikation  
```  

---  

## Nutzung des Prototyps  

```bash  
python dcf_valuation.py AAPL                 # neuestes Geschäftsjahr  
python dcf_valuation.py AAPL 16.10.2024      # tagesgenauer Stichtag  
python dcf_valuation.py "Apple" 16.10.2024   # Suche über den Namen  
python dcf_valuation.py JPM 16.10.2024       # Financial → FCFE-Pfad  
python dcf_valuation.py                      # interaktive Eingabe  
```  

Pfade lassen sich über Umgebungsvariablen setzen:  

```bash  
export SP_ZIP=/pfad/SP_2026-01-09.zip  
export RATIOS_ZIP=/pfad/ratios_and_metrics.zip  
export ERP_EXCEL=/pfad/ERP-Excel__1960-2025_.xlsx  
export RFR_EXCEL=/pfad/RiskFreeRate__1960-2026_.xlsx  
```  

---  

## Beispielbewertungen  

Bewertungsstichtag beider Beispiele: **16.10.2024**.  
 
### Apple Inc. (FCFF)  

**Rohdaten FY2024** (Mio. USD, Geschäftsjahresende 28.09.2024):  

| Kennzahl | Wert |   
|---|---|  
| Revenue | 391.035 |  
| EBIT | 123.216 |  
| CapEx | 9.447 |  
| D&A | 11.445 |  
| ΔWorking Capital | +3.651 (Freisetzung) |  
| Total Debt | 119.059 |  
| Market Cap | 3.532.988 |  
| Beta | 1,092 |  
| Risk-Free Rate | 4,02 % |  
| ERP | 4,33 % |  
| Diluted Shares | 15.242,85 Mio. |  

**Berechnete Kennzahlen:**  

| Kennzahl | Ergebnis |  
|---|---|  
| Steuersatz | 24,09 % |  
| After-Tax EBIT | 93.532 |  
| ROC | 59,91 % |  
| Netto-Reinvestition | −5.649 |  
| Reinvestitionsrate | −6,04 % |  
| FCFF (Basisjahr) | 99.181 |  
| WACC | 8,58 % |  
| g_stable | 2,02 % |  
| ROC_stable | 13,58 % |  
| RR_stable | 14,89 % |  
| WACC_stable | 7,98 % |  

Da die Reinvestitionsrate negativ ist, greift die Ersatzregel: Anker für g_stable ist das historische Umsatzwachstum (2,02 %), nicht das fundamentale Wachstum.  
 
**Ergebnis:**  
 
| Schritt | Wert (Mio. USD) |  
|---|---|  
| Σ PV(FCFF) J1–J10 | 644.916 |  
| + PV(Terminal Value) | 730.582 |  
| = Enterprise Value | 1.375.499 |  
| + Nicht-operatives Vermögen | 156.650 |  
| − Total Debt | 119.059 |  
| = Equity Value | 1.413.090 |  
| ÷ Diluted Shares | 15.242,85 Mio. |   
| **= Fairer Wert je Aktie** | **92,71 $** |   
| Marktpreis (16.10.2024) | 231,78 $ |  
| Abweichung | −60,00 % |  
| Terminal-Value-Anteil am EV | 53,11 % |  

**Vergleich QUALCOMM (QCOM):**  

| | Apple (AAPL) | QUALCOMM (QCOM) |  
|---|---|---|  
| Fairer Wert | 92,71 $ | 195,40 $ |  
| Marktpreis | 231,78 $ | 171,48 $ |  
| Abweichung | −60,00 % | +13,95 % |  

Beide Unternehmen sind Mature-Typen derselben Branche, unterscheiden sich aber um rund 74 Prozentpunkte. Ein Teil der Differenz geht auf die Ankerregel für g_stable zurück: Apples negative Reinvestitionsrate erzwingt den Rückgriff auf das historische Umsatzwachstum, während QUALCOMM die Deckelung durch den risikofreien Zins erreicht.  

### JPMorgan Chase & Co. (FCFE)  

**Rohdaten FY2024** (Mio. USD):  

| Kennzahl | Wert |  
|---|---|  
| Net Income | 53.773 |  
| BV Equity FY2024 / FY2023 | 345.836 / 317.371 |  
| Dividenden | 14.351 |  
| Netto-Aktienrückkäufe | 22.554 |  
| Beta | 1,068 |  
| Risk-Free Rate | 4,02 % |  
| ERP | 4,33 % |  
| Diluted Shares | 2.865,90 Mio. |  

**Berechnete Kennzahlen:**  

| Kennzahl | Ergebnis |  
|---|---|  
| ROE | 16,94 % |  
| Kapitalrückführung | 36.905 |  
| Equity Reinvestment | 16.868 |  
| Equity Reinvestment Rate | 31,37 % |  
| FCFE (Basisjahr) | 36.905 |   
| Cost of Equity | 8,64 % |  
| g_stable | 4,02 % |  
| ROE_stable | 13,35 % |   
| EQRR_stable | 30,11 % |  

**Ergebnis:**   

| Schritt | Wert |  
|---|---|  
| Σ PV(FCFE) J1–J10 | 307.527 Mio. USD |  
| + PV(Terminal Value) | 618.396 Mio. USD |  
| = Equity Value | 925.923 Mio. USD |  
| **= Fairer Wert je Aktie** | **323,08 $** |  
| Marktpreis (16.10.2024) | 223,64 $ |  
| Abweichung | +44,47 % |  
| Terminal-Value-Anteil | 66,79 % |  

Der hohe TV-Anteil und der enge Abstand zwischen Cost of Equity und g_stable machen dieses Ergebnis deutlich sensitiver als das Apple-Beispiel. Bei konservativerer ROE-Deckelung (CoE + 4 % statt + 5 %) sinkt der faire Wert auf rund 313 $.  

---  

## Stichprobe: 28 Unternehmen des S&P 500  

Um die Reichweite des Modells über die Fallbeispiele hinaus zu bestimmen, wurde es auf 28 Unternehmen angewandt: die 20 größten nach Marktkapitalisierung sowie 8 gezielt ausgewählte Grenzfälle.  

**Verteilung der Typen:** Mature (9), Growth (7), Declining (6), Financial (3), Young Growth (1), Unclassified (1).  

**Kernbefunde:**  

- Für reife, ertragsstarke Unternehmen mit positivem EBIT und Reinvestitionsrate unter 100 % liefert das Modell plausible Ergebnisse.  
- Bei **negativem EBIT** (Intel, Moderna, Boeing) entsteht ein negativer fairer Wert. Das ist die korrekte Anwendung der Formel auf einen Fall, für den sie nicht gedacht ist.  
- Bei **kapitalintensiven Geschäftsmodellen** (Duke Energy, NextEra) übersteigt die Netto-Reinvestition den After-Tax EBIT. Die Reinvestitionsrate liegt über 100 %, der FCFF wird negativ – obwohl das Unternehmen   profitabel wirtschaftet. Der FCFF-Pfad unterstellt, dass Investitionen aus dem operativen Ergebnis finanziert werden; Versorger finanzieren Wachstum jedoch über Fremdkapital.  
- **Zyklische Unternehmen** (Ford, Caterpillar) werden nicht erkannt und einem Lebenszyklustyp zugeordnet, ohne dass ihre Ergebnisse normalisiert würden.  
- **Visa und Mastercard** laufen über den FCFE-Pfad, weil FMP sie dem Sektor „Financial Services" zuordnet – obwohl sie als Zahlungsnetzwerke keine nennenswerte Bilanzhebelung aufweisen. Die sektorbasierte Pfadwahl ist damit gröber, als der Entwurf unterstellt.  

Diese Befunde bestimmen die Reichweite des Modells empirisch statt argumentativ.  

---  

## Grenzen des Modells  

### Terminal-Value-Sensitivität  

Der TV macht 53 % (Apple) bis 67 % (JPMorgan) des Gesamtwerts aus. Sensitivitätsanalyse für Apple, fairer Wert je Aktie in USD:  

| WACC \ g_stable | 1,02 % | 2,02 % | 3,02 % |  
|---|---|---|---|  
| 7,58 % | 100,36 | 109,14 | 121,13 |   
| **8,58 %** | 87,47 | **92,71** | 99,94 |  
| 9,58 % | 77,62 | 81,29 | 86,08 |  

Die plausible Bandbreite reicht von rund 78 $ bis 121 $ – Apple bleibt in **allen** Szenarien deutlich unter dem Marktpreis von 231,78 $. Der Befund ist damit robust gegenüber der Parametrisierung.  

### Weitere bekannte Limitationen  

| Limitation | Beschreibung |  
|---|---|  
| **Datenbindung** | Alle Fundamentaldaten stammen aus einer Quelle; Fehler und Lücken fließen ungefiltert ein |  
| **Negativer EBIT** | Der FCFF-Pfad liefert formal korrekte, ökonomisch unbrauchbare Ergebnisse |  
| **Kapitalintensive Modelle** | Reinvestitionsrate über 100 % erzeugt negative Cashflows trotz Profitabilität |  
| **Cyclical** | Zyklische Unternehmen werden nicht erkannt; eine automatisierte Normalisierung ohne Branchenkontext wäre nicht belastbar |   
| **Einmaleffekte** | Akquisitionen, Sonderabschreibungen und Restrukturierungen werden nicht bereinigt |  
| **Basisjahr** | ROC, Reinvestitionsrate und Wachstum beruhen auf einem einzelnen Geschäftsjahr |  
| **Marktdaten im Diskontsatz** | Beta, ERP und Marktwertgewichtung stammen aus Marktpreisen – das intrinsische Modell importiert damit den Preis mit, den es beurteilen soll |   
| **Bilanzanpassungen** | R&D-Kapitalisierung und Operating-Leasing-Anpassungen werden nicht vorgenommen |  
| **ERP** | Einheitlich US-ERP; länderspezifische Zuordnung geplant |  
| **Narrative** | Die qualitative Investment Story lässt sich nicht automatisieren – sie bleibt Aufgabe des Anwenders |  

---  

## Technologie-Stack  

| Komponente | Technologie |  
|---|---|  
| Sprache | Python 3 |   
| Datenbank (Entwurf) | MongoDB (`dcf_valuation_db`) |   
| Datenquelle | Financial Modeling Prep (lokale Auszüge) |  
| Kapitalkosten | Damodaran ERP-Tabellen, FRED DGS10 (stichtagsgenau) |  
| Bewertungslogik | DCF nach Damodaran – *The Little Book of Valuation* |  
| Dokumentation | LaTeX (KOMA-Script) |  

---  

## Ausblick  

Dreistufiges Projekt:  

1. **WI-Projekt** *(abgeschlossen)* – Methodik, Klassifikationslogik, Datenbankentwurf, lauffähiger Prototyp, Methodenkritik  
2. **Praxisprojekt** *(folgt)* – Produktive Umsetzung: API-Anbindung, MongoDB-Persistenz, Validierung der typspezifischen Parametrisierung  
3. **Bachelorarbeit** *(folgt)* – Evaluation an einer breiten S&P-500-Stichprobe mit Backtesting gegen die tatsächliche Kursentwicklung  

Geplante Verfeinerungen der Parametrisierung: Konvergenz von effektivem und marginalem Steuersatz, Umstellung der ROC-Deckelung auf WACC_stable, Mehrjahresglättung von ROC und Wachstumsraten, Normalisierung der Aktienrückkäufe, länderspezifisches ERP, größenabhängige ICR-Tabelle. Keine dieser Anpassungen verändert die Struktur des Modells.  

---  

## Literatur  

- Damodaran, A. (2024). *The Little Book of Valuation*  
- Damodaran, A. (2017). *Narrative and Numbers*  
- Damodaran, A. (2025). *Investment Valuation*  
- Koller, T. et al. (2020). *Valuation: Measuring and Managing the Value of Companies*  
- Brealey, R. et al. (2020). *Principles of Corporate Finance*  
- Penman, S. (2013). *Financial Statement Analysis and Security Valuation*  
- Banker, K. et al. (2016). *MongoDB in Action*  
- Financial Modeling Prep API: [financialmodelingprep.com](https://financialmodelingprep.com)  
- Damodaran Online (NYU Stern): ERP, Country Risk Premiums, Ratings & Default Spreads  

---  

## Hinweis  

Dieses Projekt dient ausschließlich wissenschaftlichen und dokumentarischen Zwecken. Die berechneten Werte sind keine Anlageempfehlung.  

---  
 
## Autor  

**Philipp Eichner** – Student Wirtschaftsinformatik, TH Köln  
