# Unternehmensbewertung mit Hilfe der DCF-Methode nach Aswath Damodaran    

WI-Projekt im Studiengang Wirtschaftsinformatik  
an der Fakultät für Informatik und Ingenieurwissenschaften  
der Technischen Hochschule Köln  

<dr>

## Inhalt  

- [1 Einleitung](#1-einleitung)  
  - [1.1 Problemstellung](#11-problemstellung)  
  - [1.2 Zielsetzung](#12-zielsetzung)  
  - [1.3 Herangehensweise](#13-herangehensweise)  

- [2 Theoretische Grundlagen](#2-theoretische-grundlagen)  
  - [2.1 Grundprinzip der Discounted-Cashflow-Bewertung](#21-grundprinzip-der-discounted-cashflow-bewertung)  
  - [2.2 Bewertungsansätze in der Unternehmensbewertung](#22-bewertungsansätze-in-der-unternehmensbewertung)  
  - [2.3 Investment Story](#23-investment-story)  
  - [2.4 Zentrale Werttreiber](#24-zentrale-werttreiber)  
  - [2.5 Intrinsische vs. relative Bewertung](#25-intrinsische-vs-relative-bewertung)  
  - [2.6 Free Cashflow to Firm (FCFF) als Bewertungsgröße](#26-free-cashflow-to-firm-fcff-als-bewertungsgröße)  
  - [2.7 Kapitalkosten und Risiko (WACC & CAPM)](#27-kapitalkosten-und-risiko-wacc--capm)  
  - [2.8 Enterprise Value, Equity Value und Terminal Value](#28-enterprise-value-equity-value-und-terminal-value)  
  - [2.9 Abgrenzung FCFF und FCFE](#29-abgrenzung-fcff-und-fcfe)  

- [3 Basis Kennzahl für die DCF-Berechnung](#3-basis-kennzahl-für-die-dcf-berechnung)  

- [4 Unternehmenstypen nach Damodaran](#4-unternehmenstypen-nach-damodaran)  

- [5 DCF-Bewertung](#5-dcf-bewertung)
  - [5.1 Bewertung nicht finanzieller Unternehmen (FCFF)](#51-bewertung-nicht-finanzieller-unternehmen-fcff)  
    - [5.1.1 Rohdaten erheben](#511-rohdaten-erheben)  
    - [5.1.2 Kennzahlen berechnen](#512-kennzahlen-berechnen)  
    - [5.1.3 Cashflows über den Prognose Zeitraum projiziert](#513-cashflows-über-den-prognose-zeitraum-projiziert)  
    - [5.1.4 Terminal Value Berechnung](#514-terminal-value-berechnung)  
    - [5.1.5 Enterprise Value und fairen Aktienkurs](#515-enterprise-value-und-fairen-aktienkurs)  
  - [5.2 Bewertung von Finanzunternehmen (FCFE)](#52-bewertung-von-finanzunternehmen-fcfe)  
    - [5.2.1 Rohdaten erheben](#521-rohdaten-erheben)  
    - [5.2.2 Kennzahlen berechnen](#522-kennzahlen-berechnen)  
    - [5.2.3 Cashflow über den Prognosezeitraum](#523-cashflow-über-den-prognosezeitraum)  
    - [5.2.4 Terminal Value Berechnung (FCFE)](#524-terminal-value-berechnung-fcfe)  
    - [5.2.5 Ableitung des fairen Aktienwertes](#525-ableitung-des-fairen-aktienwertes)  

- [6 Unternehmensanalyse und Datenbasis](#6-unternehmensanalyse-und-datenbasis)  
  - [6.1 Datenbasis](#61-datenbasis)  
  - [6.2 Datenmodell](#62-datenmodell)  
    - [6.2.1 Anforderung an die Datenbankstruktur](#621-anforderung-an-die-datenbankstruktur)  
    - [6.2.2 Datenbankstruktur und Collections](#622-datenbankstruktur-und-collections)  
    - [6.2.3 Verarbeitungsprozess](#623-verarbeitungsprozess)  
    - [6.2.4 Beispielausgabe](#624-beispielausgabe)  

- [7 Bewertungsmodell FCFF - Apple](#7-bewertungsmodell-fcff---apple)  
  - [7.1 Rohdaten (FMP, FY2024)](#71-rohdaten-fmp-fy2024)  
  - [7.2 Eigenberechnung der Kennzahlen](#72-eigenberechnung-der-kennzahlen)  
  - [7.3 Projektion über 10 Jahre und Terminal Value](#73-projektion-über-10-jahre-und-terminal-value)  
  - [7.4 Ableitung des fairen Aktienwertes](#74-ableitung-des-fairen-aktienwertes)  
  - [7.5 Ausgabe](#75-ausgabe)  

- [8 Bewertungsmodell FCFE – JPMorgan Chase & Co.](#8-bewertungsmodell-fcfe--jpmorgan-chase--co)  

- [9 Grenzen der DCF-Bewertung](#9-grenzen-der-dcf-bewertung)  
  - [9.1 Das Terminal Value Problem](#91-das-terminal-value-problem)  
  - [9.2 Garbage in, Garbage out – die Qualität der FMP-Daten](#92-garbage-in-garbage-out--die-qualität-der-fmp-daten)  
  - [9.3 Historische Daten als Zukunftsprognose](#93-historische-daten-als-zukunftsprognose)  
  - [9.4 Wo das Modell bewusst an Grenzen stößt](#94-wo-das-modell-bewusst-an-grenzen-stößt)  

- [10 Fazit](#10-fazit)  
  - [10.1 Zentrale Ergebnisse](#101-zentrale-ergebnisse)  
  - [10.2 Ausblick](#102-ausblick)  

- [Literaturverzeichnis](#literaturverzeichnis)  

##1 Einleitung  
Die Bewertung von Unternehmen spielt eine zentrale Rolle für Investoren, Analysten und Unternehmen selbst. Sie bildet die Grundlage für Investitionsentscheidungen, stra-tegische Planungen sowie die Einschätzung von Chancen und Risiken am Kapital-markt. Im Mittelpunkt steht dabei die Frage, ob der aktuelle Marktpreis einer Aktie den tatsächlichen wirtschaftlichen Wert eines Unternehmens widerspiegelt.
Eine der bekanntesten Methoden zur Bestimmung dieses sogenannten intrinsischen Wertes ist die Discounted-Cashflow-Methode (DCF), die insbesondere durch die Arbei-ten von Aswath Damodaran geprägt wurde. Sie basiert auf der Grundidee, dass sich der Unternehmenswert aus den zukünftigen Free Cashflows ableitet, die mit einem risi-koadäquaten Zinssatz – dem Weighted Average Cost of Capital (WACC) – auf den heutigen Zeitpunkt abgezinst werden. Ergänzt wird die Bewertung durch einen Terminal Value, der den Unternehmenswert über den expliziten Prognosezeitraum hinaus be-rücksichtigt. Aus der Summe dieser diskontierten Zahlungsströme lässt sich schließlich ein theoretischer Unternehmens- beziehungsweise Aktienwert ableiten. (vgl. Damo-daran, The Little Book of Valuation, 2024)  


## Autor
**Philipp Eichner** – Student Wirtschaftsinformatik

