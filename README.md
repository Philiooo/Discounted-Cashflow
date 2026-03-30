# Unternehmensbewertungsprojekt  

## Überblick  
Projekt zur **Bewertung von Unternehmen** in verschiedenen Lebenszyklusphasen (Young Growth, Growth, Mature, Declining, Financial Services, Cyclical/Commodity) mit **DCF** und **relativer Bewertung**. Basierend auf *The Little Book of Valuation* von Damodaran.  

Ziel: Unternehmenswerte schätzen, Aktienpreise ableiten und unterschiedliche Wachstums- und Kapitalstrukturannahmen analysieren.  

---  

## Methodik  

### Bewertungsansätze  
- **Intrinsic Value (DCF)**: Free Cashflows diskontiert mit WACC oder Cost of Equity, Terminal Value für ewiges Wachstum.  
- **Relative Valuation**: Vergleich mit ähnlichen Unternehmen (Multiples wie EV/EBITDA, P/E, Price-to-Book).  

### Unternehmensarten  
- **Young Growth**: Fokus auf Umsatzwachstum, Failure-adjusted Value  
- **Growth**: Reinvestitionsraten, Free Cashflows, Buchwertanpassungen  
- **Mature**: Stabilität, Managementoptimierung  
- **Declining/Distressed**: Liquidationswerte, Default-Risiko  
- **Financial Services**: ROE, Dividenden, Payout-Ratio  
- **Cyclical/Commodity**: Zyklische Anpassungen, Margen-Normalisierung  

---  

## Kernformeln  

| Kennzahl | Formel |  
|----------|--------|  
| Cost of Equity | `Rf + Beta*(Rm-Rf)` |  
| WACC | `E/(E+D)*Re + D/(E+D)*Rd*(1-T)` |  
| Free Cashflow | `EBIT*(1-T) - CapEx - ΔNWC` |
| Reinvestment Rate | `(CapEx - Depreciation + ΔNWC)/After-tax Operating Income` |  
| Terminal Value | `FCF_final*(1+g)/(WACC - g)` |  
| Equity Value | `Enterprise Value - Debt + Cash - Management Options` |  
| Share Price | `Equity Value / Shares Outstanding` |  
| ROE | `Net Income / Book Value of Equity` |  
| Operating Margin | `Operating Income / Revenue` |  
| Net Margin | `Net Income / Revenue` |  

> Detaillierte Formeln je Unternehmensart in `Rechnungen.txt` und Excel-Datei.  

---

## Datenquellen  
- Finanzdatenbanken (z. B. [FinancialModelingPrep](https://financialmodelingprep.com/))  
- Unternehmensberichte (10-K, Jahresberichte)  
- Literatur: Damodaran, *The Little Book of Valuation*  

---  

## Nutzung  
1. Repository klonen.  
2. Excel-Datei `WI - Projekt Rechnungen.xlsx` öffnen und Szenarien testen.  
3. Optional: Python-Skripte in `/scripts` nutzen für automatisierte Berechnungen.  
4. Annahmen wie Wachstum, WACC, Reinvestitionsraten oder Margen anpassen.  

---

## Autor
**Philipp Eichner** – Student Wirtschaftsinformatik

