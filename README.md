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

## 1 Einleitung  
Die Bewertung von Unternehmen spielt eine zentrale Rolle für Investoren, Analysten und Unternehmen selbst. Sie bildet die Grundlage für Investitionsentscheidungen, stra-tegische Planungen sowie die Einschätzung von Chancen und Risiken am Kapital-markt. Im Mittelpunkt steht dabei die Frage, ob der aktuelle Marktpreis einer Aktie den tatsächlichen wirtschaftlichen Wert eines Unternehmens widerspiegelt.
Eine der bekanntesten Methoden zur Bestimmung dieses sogenannten intrinsischen Wertes ist die Discounted-Cashflow-Methode (DCF), die insbesondere durch die Arbei-ten von Aswath Damodaran geprägt wurde. Sie basiert auf der Grundidee, dass sich der Unternehmenswert aus den zukünftigen Free Cashflows ableitet, die mit einem risi-koadäquaten Zinssatz – dem Weighted Average Cost of Capital (WACC) – auf den heutigen Zeitpunkt abgezinst werden. Ergänzt wird die Bewertung durch einen Terminal Value, der den Unternehmenswert über den expliziten Prognosezeitraum hinaus be-rücksichtigt. Aus der Summe dieser diskontierten Zahlungsströme lässt sich schließlich ein theoretischer Unternehmens- beziehungsweise Aktienwert ableiten. (vgl. Damo-daran, The Little Book of Valuation, 2024)  

### 1.1 Problemstellung  
Trotz ihrer weiten Verbreitung ist die DCF-Methode mit erheblichen Herausforderungen verbunden. Zukünftige Cashflows, Wachstumsraten und Kapitalkosten lassen sich nicht mit Sicherheit bestimmen, sondern müssen auf Basis von Annahmen prognosti-ziert werden. Bereits geringfügige Veränderungen zentraler Parameter wie Wachstums-rate, Reinvestitionsquote oder Diskontierungszinssatz können zu deutlich abweichen-den Bewertungsergebnissen führen.
Darüber hinaus stellt sich die Frage, ob ein einheitliches DCF-Modell der Heterogenität unterschiedlicher Unternehmenstypen gerecht werden kann. Ein wachstumsstarkes Unternehmen mit negativen Cashflows, ein etabliertes profitables Unternehmen oder ein schrumpfendes Unternehmen befinden sich in unterschiedlichen Unternehmens-phasen und erfordern entsprechend differenzierte Bewertungsansätze.
Daraus leitet sich die zentrale Forschungsfrage dieser Arbeit ab: Wie lässt sich die DCF-Methode nach Damodaran in ein regelbasiertes, automatisiertes Bewertungskon-zept überführen, das Unternehmen anhand ihrer Lebenszyklusphase differenziert und so nachvollziehbare intrinsische Unternehmensbewertungen ermöglicht?
Aus dieser übergeordneten Frage ergeben sich drei untergeordnete Teilfragen: Welche Werttreiber und Kennzahlen müssen modelliert werden, um den intrinsischen Wert sys-tematisch abzuleiten? Anhand welcher messbaren Kriterien lässt sich ein Unternehmen automatisiert einer Lebenszyklusphase zuordnen? Wo stößt ein vollständig automati-siertes Modell methodisch und datenseitig an Grenzen?  

### 1.2 Zielsetzung  
Ziel dieser Arbeit ist die Durchführung einer strukturierten Unternehmensbewertung auf Basis der DCF-Methode nach Damodaran. Im Mittelpunkt stehen die vier zentralen Werttreiber Wachstum, Profitabilität, Reinvestition und Risiko, aus denen der intrinsi-sche Wert eines Unternehmens systematisch abgeleitet wird.
Ein besonderer Fokus liegt auf der Einordnung des betrachteten Unternehmens in den Unternehmenslebenszyklus nach Damodaran. Diese Klassifikation dient als Grundlage für die Ableitung realistischer Modellannahmen sowie für die differenzierte Interpretation der Bewertungsergebnisse.
Darüber hinaus soll die Aussagekraft der DCF-Methode kritisch reflektiert werden, ins-besondere hinsichtlich ihrer Sensitivität gegenüber Annahmen sowie ihrer Grenzen bei der Anwendung auf unterschiedliche Unternehmenstypen.  

### 1.3 Herangehensweise  
Die Arbeit gliedert sich in zehn aufeinander aufbauende Kapitel. Zunächst werden in Kapitel 2 die theoretischen Grundlagen der DCF-Methode erläutert, von den zentralen Werttreibern über FCFF und WACC bis zum Terminal Value. Kapitel 3 definiert die für die Berechnung benötigten Basiskennzahlen mit ihren Formeln. Kapitel 4 beschreibt die Unternehmenstypen nach Damodaran und die Klassifikationslogik, die die Grundlage für die differenzierten Modellannahmen bildet. Kapitel 5 stellt den vollständigen DCF-Bewertungsablauf als allgemeines Rezept dar, von der Rohdatenerhebung bis zur Ab-leitung des fairen Aktienwertes. Kapitel 6 beschreibt die Datenbasis, das Datenbankde-sign der dcf_valuation_db sowie den dreiphasigen Verarbeitungsprozess. Kapitel 7 führt die Bewertung am konkreten Beispiel Apple Inc. (FY2024) durch und vergleicht das Ergebnis mit QUALCOMM als unterbewertetem Gegenbeispiel. Kapitel 8 ergänzt die FCFF-Bewertung durch ein vollständig durchgerechnetes FCFE-Beispiel am kon-kreten Fall JPMorgan Chase & Co. (FY2024) und validiert damit den zweiten Bewer-tungspfad des Modells. Kapitel 9 reflektiert kritisch die Grenzen der DCF-Methode. Die Arbeit schließt in Kapitel 10 mit einer Zusammenfassung der zentralen Ergebnisse und einem Ausblick auf das nachfolgende Praxisprojekt und die Bachelorarbeit. Ein durch-gängiges Anliegen ist dabei die Validierung des Modells: Die Klassifikationslogik wird über die Hauptbeispiele hinaus an weiteren S&P-500-Unternehmen überprüft (Kapitel 4), das Bewertungsergebnis wird durch den kontrastierenden Vergleichsfall QUAL-COMM eingeordnet (Kapitel 7), und beide Bewertungspfade werden an realen Unter-nehmen vollständig durchgerechnet (Apple und JPMorgan). Damit wird nicht nur die Konzeption, sondern auch die praktische Tragfähigkeit des regelbasierten Ansatzes belegt.  

## 2 Theoretische Grundlage  
Die Einleitung hat gezeigt, dass die DCF-Methode trotz ihrer weiten Verbreitung mit erheblichen Herausforderungen verbunden ist. Um diese fundiert bearbeiten zu können, werden in diesem Kapitel die theoretischen Grundlagen erarbeitet, auf denen das ge-samte Bewertungsmodell aufbaut.  

### 2.1 Grundprinzip der Discounted-Cashflow-Bewertung  
Die Discounted-Cashflow-Methode (DCF) gehört zu den zentralen Verfahren der Un-ternehmensbewertung und basiert auf dem Grundgedanken, dass der Wert eines Un-ternehmens durch die zukünftigen Zahlungsströme bestimmt wird, die es für seine Ka-pitalgeber generiert. Dieses Prinzip lässt sich auf eine einfache ökonomische Logik zurückführen: Ein rationaler Investor ist nur bereit, für ein Unternehmen einen Preis zu zahlen, der dem heutigen Wert der erwarteten zukünftigen Cashflows entspricht.
Nach der grundlegenden Logik der Unternehmensbewertung ergibt sich der Wert eines Vermögenswertes aus der Summe der erwarteten Cashflows, die mit einem risikoadä-quaten Zinssatz auf den Bewertungszeitpunkt diskontiert werden.
Dabei spielen drei zentrale Komponenten eine Rolle: die Höhe der erwarteten Cash-flows, das erwartete Wachstum dieser Cashflows sowie das Risiko, das mit diesen Cashflows verbunden ist. Diese drei Faktoren bilden die Grundlage nahezu aller Be-wertungsmodelle und stellen gleichzeitig die wichtigsten Werttreiber innerhalb eines DCF-Modells dar (vgl. Damodaran, The Little Book of Valuation, 2024; Koller et al., 2020, S. 103 ff.).
Ein wesentliches Merkmal der DCF-Bewertung ist die explizite Berücksichtigung des Zeitwerts des Geldes. Dieser besagt, dass ein Euro heute mehr wert ist als ein Euro in der Zukunft, da das heute verfügbare Kapital investiert werden kann und somit eine Rendite erwirtschaftet. Um zukünftige Zahlungsströme vergleichbar zu machen, wer-den diese daher mit einem Diskontierungszinssatz auf den heutigen Zeitpunkt abge-zinst.
Ein weiterer zentraler Aspekt ist die Berücksichtigung von Risiko. Unsichere Cash-flows werden stärker diskontiert als sichere, sodass Unternehmen mit hohem Risiko einen geringeren heutigen Wert aufweisen als vergleichbare Unternehmen mit stabilen und vorhersehbaren Zahlungsströmen. Damodaran betont dabei ausdrücklich, dass der Diskontierungszinssatz das gesamte Risiko eines Unternehmens widerspiegeln muss, also sowohl das operative Geschäftsrisiko als auch ggf. das finanzielle Risiko durch Verschuldung.
Das Prinzip des Zeitwerts des Geldes lässt sich formal präzise ausdrücken. Der Bar-wert (Present Value) eines zukünftigen Zahlungsstroms CF, der zum Zeitpunkt t erwar-tet wird, ergibt sich als:  

$$ Present Value =  CF/〖(1+r)〗^t $$  

Dabei ist r der Diskontierungszinssatz, der das Risiko und die Opportunitätskosten des eingesetzten Kapitals widerspiegelt. Für eine Folge von Zahlungsströmen über mehrere Perioden ergibt sich der Gesamtbarwert als Summe der einzelnen diskontierten Werte:  

$$ PV_gesamt = ∑(CF_t)/(1+WACC)^   für t = 1 bis n $$  

Diese Formel bildet das mathematische Fundament der DCF-Bewertung: Jeder zukünftige Free Cashflow wird individuell auf den heutigen Zeitpunkt abgezinst, und die Summe aller diskontierten Cashflows ergibt den Unternehmenswert. Der Diskontierungsfaktor 1/(1+r)^t nimmt mit wachsendem t exponentiell ab – weit in der Zukunft liegende Cashflows tragen daher strukturell weniger zum heutigen Unternehmenswert bei als nahe Cashflows. Dies erklärt, warum der Terminal Value – der alle Cashflows ab dem Ende des Planungszeitraums zusammenfasst – zwar einen großen nominalen Wert darstellt, sein Barwert jedoch durch den Diskontierungsfaktor erheblich komprimiert wird.  

### 2.2	Bewertungsansätze in der Unternehmensbewertung  
Zur Bestimmung des Unternehmenswerts existieren grundsätzlich zwei Ansätze: die intrinsische Bewertung und die relative Bewertung. Die intrinsische Bewertung leitet den Unternehmenswert aus den zukünftigen Free Cashflows eines Unternehmens ab und diskontiert diese mit einem risikoadäquaten Zinssatz – unabhängig von aktuellen Marktpreisen. Die relative Bewertung hingegen vergleicht ein Unternehmen anhand von Multiplikatoren (z. B. KGV oder EV/EBITDA) mit ähnlichen Unternehmen und leitet dar-aus eine Einschätzung ab, ob es im Marktvergleich über- oder unterbewertet ist. Im Rahmen dieser Arbeit bildet die intrinsische DCF-Methode die zentrale Bewertungs-grundlage; Multiples werden ergänzend zur Plausibilisierung herangezogen (vgl. Da-modaran, The Little Book of Valuation, 2024; Koller et al., 2020).  

### 2.3	Investment Story  
Ein zentrales Konzept der Unternehmensbewertung nach Aswath Damodaran ist die sogenannte „Investment Story" oder in seiner Terminologie: die Narrative. Damodaran geht davon aus, dass jede Bewertung auf einer wirtschaftlichen Geschichte basiert, die erklärt, wie ein Unternehmen künftig Umsätze, Gewinne und Cashflows generieren wird. Bewertungsmodelle bestehen daher nicht nur aus mathematischen Berechnun-gen, sondern aus der Übersetzung qualitativer Erwartungen in quantitative Annahmen, dem Übergang von Narrative to Numbers.
Die Investment Story beschreibt, wodurch ein Unternehmen wächst, welche Wettbe-werbsvorteile bestehen und welche Risiken die zukünftige Entwicklung beeinflussen. Faktoren wie Marktpotenzial, Innovationsfähigkeit oder Skalierbarkeit wirken sich direkt auf zentrale Annahmen eines DCF-Modells aus, insbesondere auf Umsatzwachstum, Margen, Reinvestitionen und Kapitalkosten.
Nach Damodaran ist eine Bewertung nur dann konsistent, wenn zwischen der erzähl-ten Unternehmensgeschichte (Narrative) und den verwendeten Zahlen (Numbers) ein logischer Zusammenhang besteht. Hohe Wachstumsraten müssen durch realistische Marktpotenziale begründet werden, während hohe Margen nachhaltige Wettbewerbs-vorteile voraussetzen. Eine Geschichte, die nicht durch die Zahlen gestützt wird oder umgekehrt Zahlen, die keine kohärente Geschichte erzählen, führt zu inkonsistenten Bewertungen.
Die Investment Story unterscheidet sich zudem je nach Unternehmenstyp: Bei Wachs-tumsunternehmen (young growth companies) steht zukünftiges Marktpotenzial im Vor-dergrund, während bei reifen Unternehmen stabile Cashflows und Effizienzgewinne dominieren. Die Investment Story bildet damit die narrative Grundlage realistischer Be-wertungsannahmen und ist ein zentraler Bestandteil des DCF-Rahmens nach Damo-daran (vgl. Damodaran, The Little Book of Valuation, 2024; Damodaran, Narrative and Numbers, 2017, S. 12 ff.). Die Frage, inwieweit ein automatisiertes Modell diese narrati-ve Komponente abbilden kann, wird in Kapitel 9 kritisch reflektiert.  

### 2.4	Zentrale Werttreiber  
Ein zentrales Konzept der Unternehmensbewertung nach Aswath Damodaran ist die Reduktion komplexer Bewertungsmodelle auf wenige grundlegende Werttreiber. Der Unternehmenswert wird im Wesentlichen durch das Zusammenspiel von Wachstum, Profitabilität, Reinvestition und Risiko bestimmt (vgl. Damodaran, The Little Book of Valuation, 2024).  
#### Wachstum (Growth)
Das erwartete Wachstum eines Unternehmens stellt einen wesentlichen Einflussfaktor dar, da steigende Umsätze langfristig zu höheren Cashflows führen. Allerdings ist Wachstum nicht automatisch wertsteigernd. Entscheidend ist vielmehr, ob die erzielte Rendite auf das investierte Kapital (Return on Capital) über den Kapitalkosten liegt. Darüber hinaus ist zu berücksichtigen, dass hohe Wachstumsraten langfristig nicht dauerhaft aufrechterhalten werden können, sondern sich mit zunehmender Unterneh-mensgröße abschwächen.  
#### Profitabilität (Margins)
Die Profitabilität bestimmt, welcher Anteil der Umsätze in operative Gewinne und damit in Cashflows umgewandelt werden kann. Kennzahlen wie die Operating Margin geben Aufschluss über die Effizienz eines Unternehmens. Hohe Margen sind jedoch häufig nicht dauerhaft stabil, da sie Wettbewerb anziehen und langfristig unter Druck geraten können. Insbesondere bei Unternehmen mit hohen Investitionen in immaterielle Vermö-genswerte kann die ausgewiesene Profitabilität verzerrt sein, da entsprechende Aus-gaben oft als Kosten erfasst werden.  
#### Reinvestitionen
Die Reinvestition bildet die Grundlage für zukünftiges Wachstum. Unternehmen müssen Kapital einsetzen, um ihre Geschäftstätigkeit auszubauen. Dabei besteht ein enger Zusammenhang zwischen Wachstum, Reinvestitionsrate und Kapitalrendite, da sich das erwartete Wachstum näherungsweise als Produkt aus Reinvestitionsrate und Re-turn on Capital darstellen lässt.  
#### Risiko (Cost of Capital)
Das Risiko eines Unternehmens wird im DCF-Modell über den Diskontierungszinssatz berücksichtigt, in der Regel durch die gewichteten Kapitalkosten (Cost of Capital). Ein höheres Risiko führt zu einem höheren Diskontsatz und somit zu einem geringeren heutigen Unternehmenswert.
Zusammenfassend hängt der Unternehmenswert maßgeblich davon ab, ob ein Unternehmen in der Lage ist, nachhaltige Überrenditen zu erzielen. Ein Mehrwert entsteht nur dann, wenn die erzielte Kapitalrendite dauerhaft über den Kapitalkosten liegt.  

### 2.5	Intrinsische vs. relative Bewertung  
Zur Bestimmung des Unternehmenswerts stehen zwei grundsätzliche Ansätze zur Ver-fügung, die sich in Wertbasis, Marktabhängigkeit und Aussagekraft unterscheiden. Die folgende Tabelle fasst die wesentlichen Unterschiede zusammen:  
|                          | Intrinsische Bewertung (DCF)           | Relative Bewertung (Multiples)                |  
|--------------------------|----------------------------------------|-----------------------------------------------|  
| Wertbasis                | Zukünftige Cashflows                   | Marktpreise vergleichbarer Unternehmen        |  
| Marktunabhängig          | Ja                                     | Nein – abhängig von Markt-bewertung der Peers |  
| Unternehmensspezifisch   | Ja – Wachstum, Risiko, Kapitalstruktur | Eingeschränkt                                 |  
| Einsatz in dieser Arbeit | Zentrale Methode                       | Ergänzend zur Plausibilisie-rung              |  



## Autor
**Philipp Eichner** – Student Wirtschaftsinformatik

