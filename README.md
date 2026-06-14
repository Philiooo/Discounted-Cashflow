# Unternehmensbewertung mit Hilfe der DCF-Methode nach Aswath Damodaran    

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

<br>  

## 1 Einleitung  
Die Bewertung von Unternehmen ist Grundlage für Investitionsentscheidungen, strategische Planung und die Einschätzung von Chancen und Risiken am Kapitalmarkt. Im Mittelpunkt steht dabei die Frage, ob der aktuelle Marktpreis einer Aktie den tatsächlichen wirtschaftlichen Wert eines Unternehmens widerspiegelt.
Eine der bekanntesten Methoden zur Bestimmung dieses sogenannten intrinsischen Wertes ist die Discounted-Cashflow-Methode (DCF), die insbesondere durch die Arbeiten von Aswath Damodaran geprägt wurde. Sie basiert auf der Grundidee, dass sich der Unternehmenswert aus den zukünftigen Free Cashflows ableitet, die mit einem risikoadäquaten Zinssatz – dem Weighted Average Cost of Capital (WACC) – auf den heutigen Zeitpunkt abgezinst werden. Ergänzt wird die Bewertung durch einen Terminal Value, der den Unternehmenswert über den expliziten Prognosezeitraum hinaus berücksichtigt. Aus der Summe dieser diskontierten Zahlungsströme lässt sich schließlich ein theoretischer Unternehmens- beziehungsweise Aktienwert ableiten. (vgl. Damodaran, The Little Book of Valuation, 2024)  


### 1.1 Problemstellung  
Trotz ihrer weiten Verbreitung ist die DCF-Methode mit erheblichen Herausforderungen verbunden. Zukünftige Cashflows, Wachstumsraten und Kapitalkosten lassen sich nicht mit Sicherheit bestimmen, sondern müssen auf Basis von Annahmen prognostiziert werden. Bereits geringfügige Veränderungen zentraler Parameter wie Wachstumsrate, Reinvestitionsquote oder Diskontierungszinssatz können zu deutlich abweichenden Bewertungsergebnissen führen.
Darüber hinaus stellt sich die Frage, ob ein einheitliches DCF-Modell der Heterogenität unterschiedlicher Unternehmenstypen gerecht werden kann. Ein wachstumsstarkes Unternehmen mit negativen Cashflows, ein etabliertes profitables Unternehmen oder ein schrumpfendes Unternehmen befinden sich in unterschiedlichen Unternehmensphasen und erfordern entsprechend differenzierte Bewertungsansätze.
Daraus leitet sich die zentrale Forschungsfrage dieser Arbeit ab: Wie lässt sich die DCF-Methode nach Damodaran in ein regelbasiertes, automatisiertes Bewertungskonzept überführen, das Unternehmen anhand ihrer Lebenszyklusphase differenziert und so nachvollziehbare intrinsische Unternehmensbewertungen ermöglicht?
Aus dieser übergeordneten Frage ergeben sich drei untergeordnete Teilfragen: Welche Werttreiber und Kennzahlen müssen modelliert werden, um den intrinsischen Wert systematisch abzuleiten? Anhand welcher messbaren Kriterien lässt sich ein Unternehmen automatisiert einer Lebenszyklusphase zuordnen? Wo stößt ein vollständig automatisiertes Modell methodisch und datenseitig an Grenzen?  

### 1.2 Zielsetzung  
Ziel dieser Arbeit ist die Durchführung einer strukturierten Unternehmensbewertung auf Basis der DCF-Methode nach Damodaran. Im Mittelpunkt stehen die vier zentralen Werttreiber Wachstum, Profitabilität, Reinvestition und Risiko, aus denen der intrinsische Wert eines Unternehmens systematisch abgeleitet wird.
Ein besonderer Fokus liegt auf der Einordnung des betrachteten Unternehmens in den Unternehmenslebenszyklus nach Damodaran. Diese Klassifikation steuert die Wahl des Bewertungspfads (FCFF bzw. FCFE) und dient der differenzierten Interpretation der Bewertungsergebnisse.
Darüber hinaus soll die Aussagekraft der DCF-Methode kritisch reflektiert werden, insbesondere hinsichtlich ihrer Sensitivität gegenüber Annahmen sowie ihrer Grenzen bei der Anwendung auf unterschiedliche Unternehmenstypen.  

### 1.3 Herangehensweise  
Die Arbeit gliedert sich in zehn aufeinander aufbauende Kapitel. Zunächst werden in Kapitel 2 die theoretischen Grundlagen der DCF-Methode erläutert, von den zentralen Werttreibern über FCFF und WACC bis zum Terminal Value. Kapitel 3 definiert die für die Berechnung benötigten Basiskennzahlen mit ihren Formeln. Kapitel 4 beschreibt die Unternehmenstypen nach Damodaran und die Klassifikationslogik, die den Bewertungspfad steuert und die Ergebnisinterpretation stützt. Kapitel 5 stellt den vollständigen DCF-Bewertungsablauf als allgemeines Rezept dar, von der Rohdatenerhebung bis zur Ableitung des fairen Aktienwertes. Kapitel 6 beschreibt die Datenbasis, das Datenbankdesign der dcf_valuation_db sowie den dreiphasigen Verarbeitungsprozess. Kapitel 7 führt die Bewertung am konkreten Beispiel Apple Inc. (FY2024) durch und vergleicht das Ergebnis mit QUALCOMM als unterbewertetem Gegenbeispiel. Kapitel 8 ergänzt die FCFF-Bewertung durch ein vollständig durchgerechnetes FCFE-Beispiel am konkreten Fall JPMorgan Chase & Co. (FY2024) und validiert damit den zweiten Bewertungspfad des Modells. Kapitel 9 reflektiert kritisch die Grenzen der DCF-Methode. Die Arbeit schließt in Kapitel 10 mit einer Zusammenfassung der zentralen Ergebnisse und einem Ausblick auf das nachfolgende Praxisprojekt und die Bachelorarbeit. Ein durchgängiges Anliegen ist dabei die Validierung des Modells: Die Klassifikationslogik wird über die Hauptbeispiele hinaus an weiteren S&P-500-Unternehmen überprüft (Kapitel 4), das Bewertungsergebnis wird durch den kontrastierenden Vergleichsfall QUALCOMM eingeordnet (Kapitel 7), und beide Bewertungspfade werden an realen Unternehmen vollständig durchgerechnet (Apple und JPMorgan). Damit wird nicht nur die Konzeption, sondern auch die praktische Tragfähigkeit des regelbasierten Ansatzes belegt.  

<br>  

## 2 Theoretische Grundlagen   
Die Einleitung hat gezeigt, dass die DCF-Methode trotz ihrer weiten Verbreitung mit erheblichen Herausforderungen verbunden ist. Um diese fundiert bearbeiten zu können, werden in diesem Kapitel die theoretischen Grundlagen erarbeitet, auf denen das gesamte Bewertungsmodell aufbaut.  

### 2.1 Grundprinzip der Discounted-Cashflow-Bewertung  
Die Discounted-Cashflow-Methode (DCF) gehört zu den zentralen Verfahren der Unternehmensbewertung und basiert auf dem Grundgedanken, dass der Wert eines Unternehmens durch die zukünftigen Zahlungsströme bestimmt wird, die es für seine Kapitalgeber generiert. Dieses Prinzip lässt sich auf eine einfache ökonomische Logik zurückführen: Ein rationaler Investor ist nur bereit, für ein Unternehmen einen Preis zu zahlen, der dem heutigen Wert der erwarteten zukünftigen Cashflows entspricht.
Nach der grundlegenden Logik der Unternehmensbewertung ergibt sich der Wert eines Vermögenswertes aus der Summe der erwarteten Cashflows, die mit einem risikoadä-quaten Zinssatz auf den Bewertungszeitpunkt diskontiert werden.
Dabei spielen drei zentrale Komponenten eine Rolle: die Höhe der erwarteten Cashflows, das erwartete Wachstum dieser Cashflows sowie das Risiko, das mit diesen Cashflows verbunden ist. Diese drei Faktoren bilden die Grundlage nahezu aller Bewertungsmodelle und stellen gleichzeitig die wichtigsten Werttreiber innerhalb eines DCF-Modells dar (vgl. Damodaran, The Little Book of Valuation, 2024; Koller et al., 2020, S. 103 ff.).
Ein wesentliches Merkmal der DCF-Bewertung ist die explizite Berücksichtigung des Zeitwerts des Geldes. Dieser besagt, dass ein Euro heute mehr wert ist als ein Euro in der Zukunft, da das heute verfügbare Kapital investiert werden kann und somit eine Rendite erwirtschaftet. Um zukünftige Zahlungsströme vergleichbar zu machen, werden diese daher mit einem Diskontierungszinssatz auf den heutigen Zeitpunkt abgezinst.
Ein weiterer zentraler Aspekt ist die Berücksichtigung von Risiko. Unsichere Cashflows werden stärker diskontiert als sichere, sodass Unternehmen mit hohem Risiko einen geringeren heutigen Wert aufweisen als vergleichbare Unternehmen mit stabilen und vorhersehbaren Zahlungsströmen. Damodaran betont dabei ausdrücklich, dass der Diskontierungszinssatz das gesamte Risiko eines Unternehmens widerspiegeln muss, also sowohl das operative Geschäftsrisiko als auch ggf. das finanzielle Risiko durch Verschuldung.
Das Prinzip des Zeitwerts des Geldes lässt sich formal präzise ausdrücken. Der Barwert (Present Value) eines zukünftigen Zahlungsstroms CF, der zum Zeitpunkt t erwartet wird, ergibt sich als:  

$$ Present Value =  CF/〖(1+r)〗^t $$  

Dabei ist r der Diskontierungszinssatz, der das Risiko und die Opportunitätskosten des eingesetzten Kapitals widerspiegelt. Für eine Folge von Zahlungsströmen über mehrere Perioden ergibt sich der Gesamtbarwert als Summe der einzelnen diskontierten Werte:  

$$ PV_gesamt = ∑(CF_t)/(1+WACC)^   für t = 1 bis n $$  

Diese Formel bildet das mathematische Fundament der DCF-Bewertung: Jeder zukünftige Free Cashflow wird individuell auf den heutigen Zeitpunkt abgezinst, und die Summe aller diskontierten Cashflows ergibt den Unternehmenswert. Der Diskontierungsfaktor 1/(1+r)^t nimmt mit wachsendem t exponentiell ab – weit in der Zukunft liegende Cashflows tragen daher strukturell weniger zum heutigen Unternehmenswert bei als nahe Cashflows. Dies erklärt, warum der Terminal Value – der alle Cashflows ab dem Ende des Planungszeitraums zusammenfasst – zwar einen großen nominalen Wert darstellt, sein Barwert jedoch durch den Diskontierungsfaktor erheblich komprimiert wird.  

### 2.2	Bewertungsansätze in der Unternehmensbewertung 
Zur Bestimmung des Unternehmenswerts existieren grundsätzlich zwei Ansätze: die intrinsische Bewertung und die relative Bewertung. Die intrinsische Bewertung leitet den Unternehmenswert aus den zukünftigen Free Cashflows eines Unternehmens ab und diskontiert diese mit einem risikoadäquaten Zinssatz – unabhängig von aktuellen Marktpreisen. Die relative Bewertung hingegen vergleicht ein Unternehmen anhand von Multiplikatoren (z. B. KGV oder EV/EBITDA) mit ähnlichen Unternehmen und leitet daraus eine Einschätzung ab, ob es im Marktvergleich über- oder unterbewertet ist. Im Rahmen dieser Arbeit bildet die intrinsische DCF-Methode die zentrale Bewertungsgrundlage; Multiples werden ergänzend zur Plausibilisierung herangezogen (vgl. Damodaran, The Little Book of Valuation, 2024; Koller et al., 2020).  

### 2.3	Investment Story  
Ein zentrales Konzept der Unternehmensbewertung nach Aswath Damodaran ist die sogenannte „Investment Story" oder in seiner Terminologie: die Narrative. Damodaran geht davon aus, dass jede Bewertung auf einer wirtschaftlichen Geschichte basiert, die erklärt, wie ein Unternehmen künftig Umsätze, Gewinne und Cashflows generieren wird. Bewertungsmodelle bestehen daher nicht nur aus mathematischen Berechnun-gen, sondern aus der Übersetzung qualitativer Erwartungen in quantitative Annahmen, dem Übergang von Narrative to Numbers.
Die Investment Story beschreibt, wodurch ein Unternehmen wächst, welche Wettbewerbsvorteile bestehen und welche Risiken die zukünftige Entwicklung beeinflussen. Faktoren wie Marktpotenzial, Innovationsfähigkeit oder Skalierbarkeit wirken sich direkt auf zentrale Annahmen eines DCF-Modells aus, insbesondere auf Umsatzwachstum, Margen, Reinvestitionen und Kapitalkosten.
Nach Damodaran ist eine Bewertung nur dann konsistent, wenn zwischen der erzählten Unternehmensgeschichte (Narrative) und den verwendeten Zahlen (Numbers) ein logischer Zusammenhang besteht. Hohe Wachstumsraten müssen durch realistische Marktpotenziale begründet werden, während hohe Margen nachhaltige Wettbewerbsvorteile voraussetzen. Eine Geschichte, die nicht durch die Zahlen gestützt wird oder umgekehrt Zahlen, die keine kohärente Geschichte erzählen, führt zu inkonsistenten Bewertungen.
Die Investment Story unterscheidet sich zudem je nach Unternehmenstyp: Bei Wachstumsunternehmen (young growth companies) steht zukünftiges Marktpotenzial im Vordergrund, während bei reifen Unternehmen stabile Cashflows und Effizienzgewinne dominieren. Die Investment Story bildet damit die narrative Grundlage realistischer Bewertungsannahmen und ist ein zentraler Bestandteil des DCF-Rahmens nach Damodaran (vgl. Damodaran, The Little Book of Valuation, 2024; Damodaran, Narrative and Numbers, 2017, S. 12 ff.). Die Frage, inwieweit ein automatisiertes Modell diese narrative Komponente abbilden kann, wird in Kapitel 9 kritisch reflektiert.  

### 2.4	Zentrale Werttreiber  
Ein zentrales Konzept der Unternehmensbewertung nach Aswath Damodaran ist die Reduktion komplexer Bewertungsmodelle auf wenige grundlegende Werttreiber. Der Unternehmenswert wird im Wesentlichen durch das Zusammenspiel von Wachstum, Profitabilität, Reinvestition und Risiko bestimmt (vgl. Damodaran, The Little Book of Valuation, 2024).  
#### Wachstum (Growth)
Das erwartete Wachstum eines Unternehmens stellt einen wesentlichen Einflussfaktor dar, da steigende Umsätze langfristig zu höheren Cashflows führen. Allerdings ist Wachstum nicht automatisch wertsteigernd. Entscheidend ist vielmehr, ob die erzielte Rendite auf das investierte Kapital (Return on Capital) über den Kapitalkosten liegt. Darüber hinaus ist zu berücksichtigen, dass hohe Wachstumsraten langfristig nicht dauerhaft aufrechterhalten werden können, sondern sich mit zunehmender Unternehmensgröße abschwächen.  
#### Profitabilität (Margins)
Die Profitabilität bestimmt, welcher Anteil der Umsätze in operative Gewinne und damit in Cashflows umgewandelt werden kann. Kennzahlen wie die Operating Margin geben Aufschluss über die Effizienz eines Unternehmens. Hohe Margen sind jedoch häufig nicht dauerhaft stabil, da sie Wettbewerb anziehen und langfristig unter Druck geraten können. Insbesondere bei Unternehmen mit hohen Investitionen in immaterielle Vermögenswerte kann die ausgewiesene Profitabilität verzerrt sein, da entsprechende Ausgaben oft als Kosten erfasst werden.  
#### Reinvestitionen
Die Reinvestition bildet die Grundlage für zukünftiges Wachstum. Unternehmen müssen Kapital einsetzen, um ihre Geschäftstätigkeit auszubauen. Dabei besteht ein enger Zusammenhang zwischen Wachstum, Reinvestitionsrate und Kapitalrendite, da sich das erwartete Wachstum näherungsweise als Produkt aus Reinvestitionsrate und Return on Capital darstellen lässt.  
#### Risiko (Cost of Capital)
Das Risiko eines Unternehmens wird im DCF-Modell über den Diskontierungszinssatz berücksichtigt, in der Regel durch die gewichteten Kapitalkosten (Cost of Capital). Ein höheres Risiko führt zu einem höheren Diskontsatz und somit zu einem geringeren heutigen Unternehmenswert.
Zusammenfassend hängt der Unternehmenswert maßgeblich davon ab, ob ein Unternehmen in der Lage ist, nachhaltige Überrenditen zu erzielen. Ein Mehrwert entsteht nur dann, wenn die erzielte Kapitalrendite dauerhaft über den Kapitalkosten liegt.  

### 2.5	Intrinsische vs. relative Bewertung  
Zur Bestimmung des Unternehmenswerts stehen zwei grundsätzliche Ansätze zur Verfügung, die sich in Wertbasis, Marktabhängigkeit und Aussagekraft unterscheiden. Die folgende Tabelle fasst die wesentlichen Unterschiede zusammen:  
|                          | Intrinsische Bewertung (DCF)           | Relative Bewertung (Multiples)                |  
|--------------------------|----------------------------------------|-----------------------------------------------|  
| Wertbasis                | Zukünftige Cashflows                   | Marktpreise vergleichbarer Unternehmen        |  
| Marktunabhängig          | Ja                                     | Nein – abhängig von Marktbewertung der Peers |  
| Unternehmensspezifisch   | Ja – Wachstum, Risiko, Kapitalstruktur | Eingeschränkt                                 |  
| Einsatz in dieser Arbeit | Zentrale Methode                       | Ergänzend zur Plausibilisierung              |  

Multiples spiegeln stets nur wider, wie der Markt vergleichbare Unternehmen gerade bewertet – nicht, was ein Unternehmen tatsächlich wert ist. Sind alle Vergleichsunternehmen überbewertet, erscheint auch das analysierte Unternehmen zu Recht bewertet. Die DCF-Methode umgeht dieses Problem, indem sie den Wert ausschließlich aus den eigenen zukünftigen Cashflows ableitet. Damodaran weist dabei darauf hin, dass jede Bewertung durch subjektive Annahmen geprägt ist („All valuations are biased“) und empfiehlt, eigene Annahmen vor der Analyse bewusst zu reflektieren (vgl. Damodaran, The Little Book of Valuation, 2024).  

### 2.6	Free Cashflow to Firm (FCFF) als Bewertungsgröße  
Zentrale Bewertungsgröße der DCF-Methode nach Damodaran ist der Free Cashflow to Firm (FCFF) – der freie Zahlungsmittelüberschuss des Unternehmens. Er beschreibt das Geld, das nach allen laufenden Kosten und notwendigen Investitionen übrigbleibt und sowohl den Eigenkapitalgebern (Aktionären) als auch den Fremdkapitalgebern (Kreditgebern) zur Verfügung steht. Da der FCFF unabhängig von der Finanzierung des Unternehmens berechnet wird, ermöglicht er eine faire Bewertung unabhängig von der Kapitalstruktur.
Entscheidend ist die Abgrenzung zum buchhalterischen Gewinn: Der Gewinn kann durch Abschreibungen, Rückstellungen oder buchhalterische Wahlrechte beeinflusst werden, ohne dass tatsächlich Geld fließt. Der FCFF hingegen basiert auf tatsächlichen Zahlungsströmen und zeigt, wie viel Liquidität ein Unternehmen wirklich generiert
(vgl. Koller et al., 2020, S. 163 ff.).
Ausgangspunkt der Berechnung ist das operative Ergebnis vor Zinsen und Steuern (EBIT); die konkrete Herleitung des FCFF erfolgt in Kapitel 5.  

### 2.7	Kapitalkosten und Risiko (WACC & CAPM)  
Zukünftige Cashflows müssen diskontiert werden, da ein Euro heute mehr wert ist als in der Zukunft und unsichere Zahlungsströme ein Risiko tragen. Der Diskontierungssatz ist der gewichtete durchschnittliche Kapitalkostensatz (WACC, Weighted Average Cost of Capital) – die Mindestrendite, die Eigen- und Fremdkapitalgeber zusammen für ihr investiertes Kapital erwarten.
Die Eigenkapitalkosten werden über das Capital Asset Pricing Model (CAPM) berechnet (vgl. Brealey et al., 2020, S. 194 ff.):  

$$ Cost of Equity = r_f + β × ERP $$  

Dabei ist r_f der risikofreie Zinssatz, β (Beta) das systematische Risiko der Aktie relativ zum Gesamtmarkt und ERP die Equity Risk Premium. Beta misst, wie stark eine Aktie im Vergleich zum Markt schwankt, ein Beta über 1,0 bedeutet höheres Risiko, unter 1,0 ein defensiveres Profil. Die ERP leitet Damodaran implizit aus aktuellen Marktpreisen ab und aktualisiert sie regelmäßig. Das CAPM bepreist dabei ausschließlich das systematische Risiko, da das unternehmensspezifische Risiko durch Diversifikation eliminiert werden kann.
Die Fremdkapitalkosten leitet Damodaran über einen synthetischen Risikoaufschlag aus dem Zinsdeckungsgrad des Unternehmens ab. Beide Komponenten fließen gewichtet in den WACC ein (vgl. Brealey et al., 2020, S. 461 ff.):  

$$ WACC = Eigenkapitalquote × Cost of Equity + Fremdkapitalquote × Cost of Debt × (1 - Steuersatz) $$  

Je höher das Risiko eines Unternehmens, desto höher der WACC und desto geringer der heutige Unternehmenswert.  

### 2.8	Enterprise Value, Equity Value und Terminal Value  
Die Bewertung folgt einer festen Kette: Die Summe der diskontierten freien Cashflows ergibt zusammen mit dem Barwert des Terminal Value den Enterprise Value – den Gesamtwert des operativen Geschäfts. Durch Addition der nicht-operativen Vermögenswerte (etwa Cash und Wertpapiere) und Abzug der Schulden ergibt sich der Equity Value, also der Wert, der den Aktionären zusteht. Geteilt durch die Anzahl der ausgegebenen Aktien folgt daraus der theoretische faire Aktienkurs.
Da ein Unternehmen nicht nur über einen begrenzten Prognosezeitraum, sondern grundsätzlich unbegrenzt fortbesteht, wird der Wert nach dem expliziten Prognosehorizont im Terminal Value zusammengefasst. Dieser bildet in der Praxis häufig den größten Anteil am Gesamtwert. Konzeptionell gilt dabei eine wichtige Grenze: Kein Unternehmen kann auf Dauer schneller wachsen als die gesamte Volkswirtschaft. Die unterstellte ewige Wachstumsrate muss daher realistisch gedeckelt werden. Die genaue Berechnung des Terminal Value wird in Kapitel 5 gezeigt; seine besondere Sensitivität gegenüber den Annahmen wird in Kapitel 9 kritisch diskutiert.  

### 2.9	Abgrenzung FCFF und FCFE  
In der DCF-Bewertung existieren zwei grundlegende Varianten, die sich in der Wahl der Cashflow-Größe und des zugehörigen Diskontierungssatzes unterscheiden: der Free Cashflow to Firm (FCFF) und der Free Cashflow to Equity (FCFE).
Der FCFF bezeichnet den Zahlungsmittelüberschuss, der einem Unternehmen nach Steuern und nach allen Reinvestitionen verbleibt – jedoch vor Zins- und Tilgungszahlungen an Fremdkapitalgeber. Er steht somit der Gesamtheit aller Kapitalgeber zur Verfügung. Diskontiert wird der FCFF mit den gewichteten Kapitalkosten (WACC), die das Risiko beider Kapitalgebergruppen widerspiegeln. Das Ergebnis ist der Enterprise Value.
Der FCFE hingegen bezeichnet den Cashflow, der nach Abzug von Zinsen, Tilgungen und Reinvestitionen ausschließlich den Eigenkapitalgebern zufließt. Er wird mit den Eigenkapitalkosten (Cost of Equity) diskontiert und liefert direkt den Equity Value. Beide Ansätze sind bei konsistenter Anwendung äquivalent und führen bei identischen Annahmen zum gleichen Ergebnis.  

|                         | FCFF              | FCFE                  |  
|-------------------------|-------------------|-----------------------|  
| Cashflow für            | Alle Kapitalgeber | Nur Eigenkapitalgeber |  
| Diskontierungssatz      | WACC              | Cost of Equity        |  
| Ergebnis                | Enterprise Value  | Equity Value          |  
| Kapitalstruktureinfluss | Im WACC enthalten | Direkt im Cashflow    |  

In dieser Arbeit wird der FCFF-Ansatz verwendet. Er bietet gegenüber dem FCFE-Ansatz einen praktischen Vorteil: Da die Kapitalstruktur ausschließlich im WACC berücksichtigt wird und nicht direkt in die Cashflow-Berechnung einfließt, ist das Modell robuster gegenüber Schwankungen in der Verschuldung eines Unternehmens. Insbesondere bei Unternehmen mit variierender Kapitalstruktur – etwa in Wachstumsphasen – liefert der FCFF-Ansatz stabilere und besser vergleichbare Ergebnisse. Damodaran empfiehlt den FCFF-Ansatz ausdrücklich für Fälle, in denen die Kapitalstruktur eines Unternehmens noch nicht als stabil betrachtet werden kann (vgl. Damodaran, The Little Book of Valuation, 2024).  

<br>  

## 3	Basiskennzahl für die DCF-Berechnung  
### 1 Revenue  
Revenue (Umsatz) bezeichnet die Erlöse aus dem Verkauf von Produkten oder Dienstleistungen. Er ist für Damodaran der Ausgangspunkt jeder Bewertung, da alle Prognosen für Gewinne und Cashflows auf der Umsatzschätzung aufbauen.  

### 2 Expected Revenue Growth  
Expected Revenue Growth beschreibt das erwartete künftige Umsatzwachstum. Es leitet sich aus Marktpotenzial und angestrebtem Marktanteil ab und bildet die Basis der Cashflow-Prognose.  

### 3 Return on Invested Capital  
Der Return on Capital (ROC) oder auch Return on Invested Capital (ROIC) misst die Rentabilität des eingesetzten Kapitals und zeigt, wie effizient ein Unternehmen Eigen- und Fremdkapital nutzt, um operative Gewinne zu erzielen. 

$$ ROC=  (EBIT ×(1-Steuersatz))/(Investiertes Kapital) $$  

Der ROC spielt eine wichtige Rolle bei der Unternehmensbewertung, da er gemeinsam mit der Reinvestitionsrate das zukünftige Wachstum eines Unternehmens beeinflusst. Ein Unternehmen schafft dabei nur dann zusätzlichen Wert, wenn der ROC über den Kapitalkosten (WACC) liegt (vgl. Damodaran, The Little Book of Valuation, 2024; Koller et al., 2020, S. 212 ff.).  

### 4 Operating Income (EBIT)  
Das Operating Income bzw. EBIT (Earnings Before Interest and Taxes) bezeichnet den operativen Gewinn eines Unternehmens vor Zinsen und Steuern. Es wird durch den Abzug der operativen Aufwendungen, wie Material- und Personalkosten, vom Umsatz berechnet und zeigt die Profitabilität der gewöhnlichen Geschäftstätigkeit. Das Operating Income stellt eine zentrale Kennzahl in der Unternehmensbewertung dar, da es die Grundlage für die Berechnung des Free Cashflow to the Firm (FCFF) sowie den Return on Invested Capital (ROC) bildet. Zusätzlich dient es zur Ermittlung wichtiger Kennzahlen wie der operativen Marge und des Zinsdeckungsgrads.  

### 5 Fundamentales g  
Das fundamentale Wachstum (g) beschreibt die nachhaltige Wachstumsrate eines Unternehmens, die sich direkt aus seinen operativen Kennzahlen ableitet. Es ergibt sich als Produkt aus Reinvestitionsrate und Return on Invested Capital:  

$$ g = Reinvestitionsrate × ROIC $$  

Diese Formel macht den ökonomischen Zusammenhang zwischen Wachstum und Kapitaleffizienz sichtbar: Ein Unternehmen kann nur dann nachhaltig wachsen, wenn es ausreichend reinvestiert und gleichzeitig eine hohe Rendite auf das eingesetzte Kapital erzielt. Wachstum ohne ausreichende Kapitalrendite schafft dabei keinen Unternehmenswert, sondern vernichtet ihn. Das fundamentale g dient im Modell als Ausgangspunkt für die Schätzung der stabilen Wachstumsrate (g_stable) im Terminal Value.  

### 6 After-tax EBIT  
After-tax EBIT (auch After-tax Operating Income oder EBIT (1−t)) beschreibt das operative Ergebnis eines Unternehmens nach Abzug der Steuern, aber vor Zinsen.  

$$ After tax EBIT=EBIT ×(1-Steuersatz) $$  

In der theoretischen Bewertungslogik nach Damodaran wird hierfür der marginale Steuersatz angesetzt, da er die langfristige steuerliche Belastung zusätzlicher Gewinne am besten abbildet. Im vorliegenden Modell wird aus Gründen der Automatisierbarkeit und Datenverfügbarkeit der effektive Steuersatz verwendet, der sich unmittelbar aus den über die FMP-API verfügbaren Größen ableiten lässt (Income Tax Expense / Income Before Tax). Für ein reifes Unternehmen mit stabiler Ertragslage liegen marginaler und effektiver Steuersatz nah beieinander, sodass die Vereinfachung das Bewertungsergebnis nur geringfügig beeinflusst; die Konvergenz beider Sätze in der stabilen Phase wäre eine mögliche Verfeinerung im Praxisprojekt. Die Kennzahl unterstellt eine schuldenfreie Betrachtung des Unternehmens, da steuerliche Vorteile aus Fremdkapital nicht direkt im Cashflow berücksichtigt werden, sondern später in den Kapitalkosten (WACC) enthalten sind. So wird eine Doppelzählung vermieden. After-tax EBIT bildet eine zentrale Grundlage für die Unternehmensbewertung, da es als Ausgangspunkt für den Free Cashflow to the Firm (FCFF) dient und gleichzeitig zur Berechnung der Kapitalrendite (ROC) verwendet wird (vgl. Penman, 2013, S. 78 ff.).  

### 7 Reinvestment  
Reinvestment bezeichnet Investitionen eines Unternehmens in zukünftiges Wachstum, beispielsweise durch Investitionen in Anlagen, Forschung oder Working Capital. Es umfasst insbesondere Netto-Investitionen sowie Veränderungen des Betriebskapitals, die notwendig sind, um zukünftige Umsätze und Gewinne zu steigern. Die Höhe der Reinvestitionen beeinflusst dabei direkt das zukünftige Wachstum eines Unternehmens.  

### 8 Reinvestment Rate  
Die Reinvestment Rate (Reinvestitionsrate) beschreibt den Anteil des operativen Gewinns nach Steuern, der wieder in das Unternehmen investiert wird, um zukünftiges Wachstum zu ermöglichen. Sie umfasst dabei insbesondere Netto-Investitionen sowie Veränderungen des Working Capital.  

$$ Reinvestment Rate=  Reinvestment/(After tax EBIT) $$  

Die Reinvestitionsrate ist ein zentraler Werttreiber, da das zukünftige Wachstum eines Unternehmens wesentlich durch die Kombination aus Reinvestitionsrate und Return on Invested Capital (ROC) bestimmt wird. Gleichzeitig reduziert eine höhere Reinvestitionsrate kurzfristig den Free Cashflow, kann jedoch langfristig den Unternehmenswert steigern.  

### 9 Capital Expenditures (CapEx)  
Capital Expenditures (CapEx) bezeichnen die Investitionsausgaben eines Unternehmens in langfristige Sachanlagen wie Maschinen, Gebäude oder IT-Infrastruktur. Sie fließen nicht direkt in die Gewinn- und Verlustrechnung ein, sondern werden über die Nutzungsdauer abgeschrieben. Im DCF-Modell sind CapEx ein zentraler Bestandteil der Netto-Reinvestition. Sie repräsentieren den Kapitalabfluss, den ein Unternehmen aufwenden muss, um sein operatives Geschäft aufrechtzuerhalten und auszubauen. Ein Unternehmen mit hohem Wachstum weist typischerweise einen höheren CapEx-Bedarf auf als ein reifes Unternehmen in der stabilen Phase.  

### 10 Depreciation & Amortisation (D&A)  
Depreciation & Amortization bezeichnet die planmäßige Abschreibung auf Sachanlagen (Depreciation) und immaterielle Vermögenswerte (Amortization). D&A ist ein nicht zahlungswirksamer Aufwand, das heißt, es fließt kein Geld ab, obwohl es in der GuV als Kosten erscheint. In der Netto-Reinvestitionsformel wird D&A vom CapEx subtrahiert, weil Abschreibungen den bereits getätigten Investitionen entsprechen, die das Unternehmen lediglich zurückerhält. Der relevante Reinvestitionsbedarf ist daher nur der Teil der CapEx, der über die Abschreibungen hinausgeht.  

### 11 Working Capital und Δ Working Capital  
Das Working Capital (Nettoumlaufvermögen) bezeichnet die Differenz zwischen kurzfristigen Vermögenswerten (z. B. Forderungen, Vorräte) und kurzfristigen Verbindlichkeiten (z. B. Lieferantenverbindlichkeiten). Es spiegelt das im laufenden Geschäftsbetrieb gebundene Kapital wider. Für das DCF-Modell relevant ist die Veränderung des Working Capital (Δ Working Capital): Steigt das Working Capital, bindet das Unternehmen zusätzliches Kapital im Umlaufvermögen, das ist eine Reinvestition, die den freien Cashflow mindert. Sinkt es, wird Kapital freigesetzt. Δ Working Capital fließt daher gemeinsam mit CapEx und D&A in die Berechnung der Netto-Reinvestition ein. Zu beachten ist die Vorzeichenkonvention der Datenquelle: Die verwendete API gibt einen Anstieg des Working Capital (eine Kapitalbindung) als negativen und eine Freisetzung als positiven Wert aus. Da die Reinvestitionsformel die Kapitalbindung mit positivem Vorzeichen benötigt, wird der gelieferte Wert vor der Berechnung umgekehrt. Konkret bedeutet das für das spätere Apple-Beispiel (Kapitel 7): Der in den Rohdaten ausgewiesene Wert von +3.651 (Tabelle 7.1) kennzeichnet nach API-Konvention eine Freisetzung von Working Capital und geht daher mit umgekehrtem Vorzeichen, also −3.651, in die Reinvestitionsformel ein. Übersteigen die Abschreibungen die Investitionen und wird zugleich Working Capital freigesetzt, kann die Netto-Reinvestition eines Geschäftsjahres negativ werden; der freie Cashflow liegt dann über dem operativen Gewinn nach Steuern. Genau dieser Fall tritt bei Apple ein: Da die Abschreibungen (11.445) die Investitionen (9.447) übersteigen und zusätzlich Working Capital freigesetzt wird, ergibt sich eine negative Netto-Reinvestition von −5.649 (Tabelle 7.2). Dieser Effekt ist ein Einzeljahreseffekt und wird über die lineare Konvergenz der Reinvestitionsrate zur stabilen Phase ausgeglichen.  

### 12 Invested Capital  
Das Invested Capital (investiertes Kapital) bezeichnet das gesamte Kapital, das einem Unternehmen für seinen operativen Betrieb zur Verfügung steht, unabhängig davon, ob es aus Eigen- oder Fremdkapital stammt. Es wird berechnet als Summe aus Buchwert des Eigenkapitals und verzinslichen Verbindlichkeiten, abzüglich nicht betriebsnotwendiger liquider Mittel:  

$$ Invested Capital = BV Eigenkapital + Debt - Cash $$  

Das investierte Kapital bildet die Basis für die Berechnung des ROC und zeigt, wie viel Kapital das Unternehmen einsetzen muss, um seine operativen Ergebnisse zu erzielen. Ein effizientes Unternehmen erzielt hohe Gewinne bei geringem investiertem Kapital.  

### 13 Free Cashflow (FCFF)  
Der Free Cashflow to Firm (FCFF) beschreibt den Zahlungsmittelüberschuss, der einem Unternehmen nach Steuern und nach allen notwendigen Reinvestitionen für zukünftiges Wachstum verbleibt, jedoch vor Zins- und Tilgungszahlungen an Fremdkapitalgebern. Er stellt somit den gesamten Cashflow dar, der sowohl Eigen- als auch Fremdkapitalgebern zur Verfügung steht.  

$$ FCFF=AfterTax EBIT × (1 - Reinvestitionsrate) $$  

Die Reinvestition umfasst dabei Netto-Investitionen sowie Veränderungen des Working Capital. Wichtig ist, dass die Steuern dabei so behandelt werden, als hätte das Unternehmen keine Schulden, um Doppelzählungen von Steuervorteilen zu vermeiden. Der FCFF ist eine zentrale Größe in der Unternehmensbewertung, da er die Basis für die Diskontierung mit den gewichteten Kapitalkosten (WACC) bildet und somit den Unternehmenswert des operativen Geschäfts bestimmt.  

### 14 Free Cashflow to Equity  
Der Free Cashflow to Equity (FCFE) beschreibt den Zahlungsmittelüberschuss, der ausschließlich den Eigenkapitalgebern zufließt, nachdem alle operativen Aufwendungen, Steuern, Reinvestitionen sowie Zins- und Tilgungszahlungen an Fremdkapitalgeber berücksichtigt wurden. Im Unterschied zum FCFF, der allen Kapitalgebern zur Verfügung steht und mit dem WACC diskontiert wird, wird der FCFE mit den Cost of Equity abgezinst und führt unmittelbar zum Equity Value, ohne den Umweg über den Enterprise Value. Im vorliegenden Modell bildet der FCFE die Bewertungsgröße für Finanzunternehmen, bei denen sich Reinvestition, investiertes Kapital und WACC nicht sinnvoll abgrenzen lassen. Er wird vereinfacht als Nettoergebnis abzüglich des einbehaltenen Eigenkapitals (Equity Reinvestment) ermittelt:  

$$ FCFE = Net Income - Equity Reinvestment $$  

Beide Ansätze sind bei konsistenter Anwendung äquivalent; Damodaran empfiehlt den FCFE-Pfad jedoch überall dort, wo Verschuldung selbst Teil des operativen Geschäfts ist, wie bei Banken und Versicherern (vgl. Damodaran, The Little Book of Valuation, 2024).  

### 15 Net Income  
Das Net Income (Jahresüberschuss) bezeichnet den Gewinn eines Unternehmens nach Abzug sämtlicher Aufwendungen, einschließlich Zinsen und Steuern. Es ist die Ergebnisgröße, die den Eigenkapitalgebern nach Bedienung aller übrigen Ansprüche verbleibt. Während im FCFF-Pfad das EBIT als finanzierungsneutrale Ausgangsgröße dient, bildet im FCFE-Pfad das Net Income den Startpunkt der Bewertung, da Zinsaufwendungen bei Finanzunternehmen eine operative und keine reine Finanzierungsgröße darstellen. Es ist zugleich die Basis für die Berechnung des Return on Equity sowie des einbehaltenen Eigenkapitals.  

### 16 Return on Equity (ROE)  
Der Return on Equity (ROE) misst die Rentabilität des eingesetzten Eigenkapitals und gibt an, wie effizient ein Unternehmen das Kapital seiner Eigentümer einsetzt, um Gewinne zu erzielen. Im FCFE-Pfad tritt der ROE an die Stelle des ROC aus dem FCFF-Modell. Er wird als Verhältnis des Jahresüberschusses zum Buchwert des Eigenkapitals des Vorjahres berechnet:  

$$ ROE =  (Net Income)/(BV Eigenkapital (t-1)) $$  

Analog zum ROC im FCFF-Modell bildet der ROE gemeinsam mit der Equity Reinvestment Rate den zentralen Werttreiber des eigenkapitalbasierten Wachstums. Ein Unternehmen schafft nur dann zusätzlichen Wert für seine Aktionäre, wenn der ROE die Cost of Equity übersteigt (vgl. Damodaran, The Little Book of Valuation, 2024).  

### 17 Equity Reinvestment und Equity Reinvestment Rate  
Das Equity Reinvestment bezeichnet den Teil des Jahresüberschusses, den ein Unternehmen einbehält und in sein Eigenkapital reinvestiert, statt ihn an die Aktionäre auszuschütten. Es entspricht dem FCFE-Pendant zur Netto-Reinvestition im FCFF-Modell und wird vereinfacht als Veränderung des Buchwert-Eigenkapitals gegenüber dem Vorjahr ermittelt:  

$$ Equity Reinvestment = BV Eigenkapital_t  - BV Eigenkapital_(t-1) $$  

Die Equity Reinvestment Rate beschreibt den Anteil des Jahresüberschusses, der einbehalten wird, und ersetzt im FCFE-Pfad die Reinvestitionsrate des FCFF-Modells:  

$$ Equity Reinvestment Rate =  (Equity Reinvestment)/(Net Income) $$  

Gemeinsam mit dem ROE bestimmt die Equity Reinvestment Rate das nachhaltige Wachstum des Eigenkapitals (g = Equity Reinvestment Rate × ROE) und ist damit der eigenkapitalbasierte Anker für die Wachstumsprognose im FCFE-Pfad.  

### 18 Payout Ratio  
Die Payout Ratio (Ausschüttungsquote) gibt an, welcher Anteil des Jahresüberschusses in Form von Dividenden an die Aktionäre ausgeschüttet wird. Sie ist das Gegenstück zur Equity Reinvestment Rate: Was nicht einbehalten und reinvestiert wird, steht grundsätzlich für Ausschüttungen zur Verfügung. Berechnet wird sie als Verhältnis der gezahlten Dividenden zum Jahresüberschuss:  

$$ Payout Ratio =  (Dividends Paid)/(Net Income)$$  

Im Modell dient die Payout Ratio als Grundlage für eine alternative, dividendenbasierte Bewertung (Dividend Discount Model) und ermöglicht eine Plausibilisierung des über das Equity Reinvestment abgeleiteten FCFE (vgl. Damodaran, The Little Book of Valuation, 2024).  

### 19 WACC  
Der Weighted Average Cost of Capital (WACC) beschreibt die durchschnittlichen Kapitalkosten eines Unternehmens aus Eigen- und Fremdkapital. Er dient als Diskontierungszinssatz in der Unternehmensbewertung, um zukünftige Free Cashflows auf ihren heutigen Wert abzuzinsen und so den Unternehmenswert (Enterprise Value) zu bestimmen. 
Der WACC setzt sich aus den gewichteten Kosten der beiden Finanzierungsquellen zusammen: den Eigenkapitalkosten, die das Risiko der Aktionäre widerspiegeln und häufig über das CAPM ermittelt werden, sowie den Fremdkapitalkosten nach Steuern, da Zinsaufwendungen steuerlich absetzbar sind. Dabei werden die Anteile von Eigen- und Fremdkapital auf Basis von Marktwerten gewichtet. Zudem berücksichtigt der WACC das Risiko des operativen Geschäfts: Je höher das Risiko eines Unternehmens, desto höher der WACC und desto geringer der heutige Wert zukünftiger Cashflows.  

### 20 Cost of Equity  
Die Cost of Equity (Eigenkapitalkosten) bezeichnen die Mindestrendite, die Eigenkapitalgeber für ihre Investition in ein Unternehmen erwarten. Da Eigenkapitalgeber im Insolvenzfall nachrangig bedient werden, ist ihr Risiko höher als das von Fremdkapitalgebern, weshalb sie eine entsprechend höhere Rendite fordern. Die Eigenkapitalkosten werden über das Capital Asset Pricing Model (CAPM) ermittelt:  

$$ Cost of Equity = RiskFreeRate + β × ERP$$  

Dabei ist r_f der risikofreie Zinssatz, β das systematische Risiko der Aktie und ERP die Equity Risk Premium. In der DCF-Bewertung fließen die Eigenkapitalkosten im FCFF-Pfad als Komponente in den WACC ein, im FCFE-Pfad dienen sie unmittelbar als Diskontierungssatz für die Cashflows an die Eigenkapitalgeber.  

### 21 Cost of Debt after-tax  
Die Cost of Debt after-tax bezeichnen die effektiven Kosten des Fremdkapitals nach Berücksichtigung des steuerlichen Zinsabzugs. Da Zinsaufwendungen in den meisten Steuersystemen steuerlich absetzbar sind, verringert sich die effektive Belastung für das Unternehmen. Die Formel lautet:  

$$ Cost of Debt (after-tax) = (RiskFree Rate + Default Spread) × (1 - Steuersatz) $$  

Durch den Steuervorteil sind Fremdkapitalkosten in der Regel günstiger als Eigenkapitalkosten, was zu einer bevorzugten Nutzung von Fremdkapital in der Kapitalstruktur führen kann. In der WACC-Berechnung werden die Fremdkapitalkosten stets nach Steuern verwendet, um diesen Vorteil korrekt abzubilden.  

### 22 Beta  
Beta (β) ist ein Maß für das systematische Risiko einer Aktie im Verhältnis zum Gesamtmarkt und gibt an, wie stark der Kurs eines Wertpapiers auf Marktbewegungen reagiert. Ein Beta von 1 bedeutet, dass sich die Aktie gleichläufig mit dem Markt bewegt; ein Beta über 1 weist auf überdurchschnittliche Schwankungen hin, ein Beta unter 1 auf unterdurchschnittliche. In der Unternehmensbewertung wird Beta verwendet, um die Eigenkapitalkosten über das CAPM zu bestimmen, da es das nicht diversifizierbare Marktrisiko widerspiegelt, für das Investoren eine Risikoprämie fordern. Das im Modell verwendete Beta ist das sogenannte Levered Beta, also das Beta unter Berücksichtigung der tatsächlichen Kapitalstruktur des Unternehmens. Es erfasst sowohl das operative Risiko des Geschäfts als auch das finanzielle Risiko durch Fremdkapital. Zum Vergleich: das Unlevered Beta bereinigt diesen Verschuldungseffekt und misst nur das operative Risiko. Da das CAPM die Eigenkapitalkosten aus Sicht des Aktionärs berechnet, ist das Levered Beta die korrekte Größe der Aktionär trägt schließlich auch das Risiko der Verschuldung mit.  

### 23 Equity Risk Premium (ERP)  
Die Equity Risk Premium (ERP) bezeichnet die zusätzliche Rendite, die Investoren im Vergleich zu einer risikofreien Anlage für das Eingehen von Aktienmarktrisiken erwarten. Sie spiegelt die Entschädigung für das systematische Risiko des Gesamtmarktes wider und bildet gemeinsam mit dem risikofreien Zinssatz und Beta die Grundlage der Eigenkapitalkostenberechnung im CAPM.
Die ERP wird entweder historisch aus vergangenen Markt- und Anleiherenditen abgeleitet oder implizit aus aktuellen Marktpreisen geschätzt. Damodaran empfiehlt die Verwendung einer impliziten, zukunftsorientierten ERP, da historische Werte durch vergangene Ausnahmen verzerrt sein können. Eine höhere ERP erhöht die Eigenkapitalkosten und senkt damit den heutigen Unternehmenswert. Der im Modell verwendete Wert von 4,53 % entspricht der von Damodaran implizit geschätzten ERP für die USA, Stand Januar 2025. Dieser Wert wird regelmäßig auf damodaran.com aktualisiert und basiert auf einer Rückrechnung aus aktuellen S&P-500-Marktpreisen. Die einheitliche Verwendung der US-amerikanischen ERP für Unternehmen jeder Herkunft stellt eine bewusste Vereinfachung dar, deren Grenzen und geplante Weiterentwicklung in Kapitel 9.4 diskutiert werden.  

### 24 Risikofreier Zinssatz (Risk Free Rate)  
Der risikofreie Zinssatz bezeichnet die Rendite einer Anlage ohne Ausfallrisiko und dient als Ausgangspunkt für die Bestimmung aller Kapitalkosten. In der Praxis wird häufig die Rendite langfristiger Staatsanleihen stabiler Volkswirtschaften (z. B. 10-jährige US-Treasuries oder deutsche Bundesanleihen) als Näherungswert verwendet. Der risikofreie Zinssatz beeinflusst sowohl die Eigenkapitalkosten über das CAPM als auch die Fremdkapitalkosten und stellt zudem die natürliche Obergrenze für die nachhaltige Wachstumsrate im Terminal Value dar.  

### 25 ICR – Zinsdeckungsgrad  
Der Interest Coverage Ratio (ICR) bzw. Zinsdeckungsgrad misst, wie gut ein Unternehmen seine Zinsaufwendungen durch das operative Ergebnis decken kann. Er wird berechnet als:  

$$ ICR=EBIT/Zinsaufwand $$  

Ein hoher ICR signalisiert, dass das Unternehmen seine Zinsverpflichtungen komfortabel bedienen kann und ein geringes Ausfallrisiko besteht. In der Unternehmensbewertung nach Damodaran dient der ICR als Grundlage für die Bestimmung des synthetischen Default Spreads: Je höher der Zinsdeckungsgrad, desto niedriger der Risikoaufschlag auf die Fremdkapitalkosten.  

### 26 Synthetischer Default Spread  
Der synthetische Default Spread ist ein Risikoaufschlag, der auf den risikofreien Zinssatz addiert wird, um die Fremdkapitalkosten eines Unternehmens zu schätzen. Er wird auf Basis des Zinsdeckungsgrads (ICR) aus einer von Damodaran entwickelten Tabelle abgeleitet und approximiert die Kreditwürdigkeit des Unternehmens, auch wenn keine offizielle Bonitätseinstufung (Credit Rating) vorliegt. Ein niedriger Zinsdeckungsgrad deutet auf ein höheres Ausfallrisiko hin und führt zu einem höheren synthetischen Default Spread, was die Fremdkapitalkosten erhöht und den Unternehmenswert entsprechend mindert.
Die folgende Tabelle zeigt die im Modell verwendeten ICR-Schwellenwerte und die daraus abgeleiteten synthetischen Ratings und Default Spreads nach Damodaran. Ein höherer Zinsdeckungsgrad führt zu einem niedrigeren Spread und damit zu günstigeren Fremdkapitalkosten.   

| ICR-Klasse (EBIT / Zinsaufwand) | Synthetisches Rating | Default Spread | Interpretation                            |  
|---------------------------------|----------------------|----------------|-------------------------------------------|  
| ICR ≥ 8,50                      | AAA                  | 0,60 %         | Sehr geringes Ausfallrisiko               |  
| 6,50 ≤ ICR < 8,50               | AA                   | 0,80 %         | Sehr gute Bonität                         |  
| 5,50 ≤ ICR < 6,50               | A+                   | 1,00 %         | Gute Bonität, geringe Risiken             |  
| 4,25 ≤ ICR < 5,50               | A                    | 1,20 %         | Gute Bonität                              |  
| 3,00 ≤ ICR < 4,25               | A−                   | 1,50 %         | Befriedigende Bonität                     |  
| 2,50 ≤ ICR < 3,00               | BBB                  | 2,00 %         | Ausreichende Bonität                      |  
| 2,00 ≤ ICR < 2,50               | BB                   | 2,50 %         | Spekulativ, erhöhtes Risiko               |  
| 1,75 ≤ ICR < 2,00               | B+                   | 4,00 %         | Spekulativ, hohes Risiko                  |  
| 1,50 ≤ ICR < 1,75               | B                    | 5,50 %         | Sehr spekulativ                           |  
| 1,25 ≤ ICR < 1,50               | B−                   | 7,00 %         | Sehr spekulativ, Zahlungsprobleme möglich |  
| ICR < 1,25                      | CCC/D                | 12,00 %        | Nahe Zahlungsunfähigkeit / Default        |  


### 27 Eigenkapitalquote und Fremdkapitalquote  
Die Eigenkapitalquote und Fremdkapitalquote beschreiben die Anteile von Eigen- und Fremdkapital am gesamten Kapital eines Unternehmens und bilden die Gewichtungsfaktoren im WACC. Für die Bewertung werden stets Marktwerte verwendet – nicht Buchwerte:  

$$ Eigenkapitalquote= Market Cap / (Market Cap + Debt) $$  

$$ Fremdkapitalquote= Debt / (Market Cap + Debt) $$  

Eine hohe Fremdkapitalquote senkt den WACC durch den Steuervorteil der Zinsen (Tax Shield), erhöht jedoch gleichzeitig das finanzielle Risiko für Eigenkapitalgeber, was sich in einem höheren Beta und damit höheren Eigenkapitalkosten niederschlägt. Die optimale Kapitalstruktur balanciert diese gegenläufigen Effekte.  

### 28 ROC_stable (stabiler ROC)  
Der ROC_stable bezeichnet die Kapitalrendite, die für die stabile Phase in der Terminal-Value-Berechnung angesetzt wird. Da Überrenditen (ROC > WACC) im Wettbewerb langfristig nicht aufrechtzuerhalten sind, wird der ROC in der Reifephase nach Damodaran auf einen realistischen, nachhaltigen Wert begrenzt. Als Obergrenze gilt dabei in der Regel der historische ROC des Unternehmens zuzüglich eines moderaten Aufschlags auf den WACC:  

$$ ROC_stable = MIN(ROC_historisch ; WACC + 5%) $$  

Damodaran nennt in „The Little Book of Valuation“ einen Korridor von vier bis fünf Prozent als nachhaltiges Maß für Überrenditen in der stabilen Phase. Im Modell wird der obere Rand dieses Korridors – also fünf Prozent – als Deckelung gewählt. Diese Entscheidung folgt dem Prinzip der konservativen Schätzung: Eine höhere Deckelung würde unrealistisch hohe Kapitalrenditen in der Ewigkeitsphase zulassen und den Terminal Value systematisch überschätzen. Die Wahl des oberen Rands (statt etwa 4%) stellt gleichzeitig sicher, dass ertragsstarken Unternehmen ein realistischer – wenn auch begrenzter – Wettbewerbsvorteil zugestanden wird, ohne die von Damodaran gesetzte Obergrenze zu überschreiten.
Ein ROC_stable, der dem WACC entspricht, impliziert, dass jede weitere Investition keinen zusätzlichen Unternehmenswert schafft, da Rendite und Kapitalkosten ausgeglichen sind.  

### 29 g_stable (stabile Wachstumsrate)  
Die stabile Wachstumsrate (g_stable) bezeichnet die ewige Wachstumsrate, die im Terminal Value angesetzt wird, nachdem das Unternehmen in eine reife Wachstumsphase übergegangen ist. Sie muss langfristig nachhaltig und konsistent mit dem Wachstum der Gesamtwirtschaft sein. Nach Damodaran darf g_stable die Wachstumsrate der Volkswirtschaft, in der das Unternehmen tätig ist, nicht übersteigen – in der Praxis wird häufig der risikofreie Zinssatz als natürliche Deckelung herangezogen:  

$$ g_stable = MIN(RiskFree Rate ; g_fundamental) $$  

Eine zu hoch angesetzte stabile Wachstumsrate führt zu einer erheblichen Überbewertung des Terminal Value und damit des gesamten Unternehmenswertes. Grundsätzlich dient das fundamentale Wachstum g = Reinvestitionsrate × ROC als Anker für g_stable. In Fällen, in denen die Reinvestitionsrate im Basisjahr negativ ist, etwa weil die Abschreibungen die Investitionen übersteigen und zugleich Working Capital freigesetzt wird, ergibt das fundamentale g einen negativen Wert, der als ewige Wachstumsrate ökonomisch unplausibel wäre. Ein dauerhaft fortbestehendes, profitables Unternehmen kann nicht mit einer negativen Wachstumsrate in die Ewigkeit fortgeschrieben werden. In diesen Fällen wird daher ersatzweise das historische Umsatzwachstum als Anker verwendet, das Damodaran ebenfalls als zulässigen Ausgangspunkt für die Wachstumsprognose nennt (vgl. Damodaran, The Little Book of Valuation, 2024). Die Deckelung durch den risikofreien Zins bleibt in beiden Fällen erhalten, sodass g_stable die natürliche Obergrenze nie überschreitet.  

### 30 Reinvestitionsrate_stable  
Die stabile Reinvestitionsrate beschreibt den Anteil des operativen Gewinns nach Steuern, den das Unternehmen in der Reifephase reinvestieren muss, um die angesetzte stabile Wachstumsrate (g_stable) aufrechtzuerhalten. Sie ergibt sich direkt aus dem Zusammenhang zwischen Wachstum, Reinvestition und Kapitalrendite:  

$$ Reinvestitionsrate_stable=g_stable/(ROIC_stable) $$  

Konsistenz zwischen Wachstumsrate, Reinvestitionsrate und ROC ist entscheidend für eine valide Terminal-Value-Berechnung. Eine stabile Reinvestitionsrate, die zu niedrig angesetzt wird, würde implizieren, dass das Unternehmen ohne nennenswerte Investitionen dauerhaft wächst – eine wirtschaftlich nicht haltbare Annahme.  

### 31 Beta_stable  
In der stabilen Phase wird das Beta einheitlich auf 1,0 gesetzt. Dahinter steht die Annahme, dass ein reifes Unternehmen langfristig in seinem systematischen Risiko zum Marktdurchschnitt konvergiert: Unternehmensspezifische Wachstums- und Risikoprofile, die in frühen Phasen ein erhöhtes oder vermindertes Beta begründen, verlieren mit zunehmender Reife an Bedeutung, sodass sich das Unternehmen risikoseitig dem Gesamtmarkt (β = 1,0) annähert. Dies wirkt sich unmittelbar auf die Cost of Equity der stabilen Phase aus, die in den Terminal Value eingehen.  

### 32 Return on Equity stable – FCFE  
Im FCFE-Pfad tritt der Return on Equity (ROE) an die Stelle des ROC. Analog zur Begrenzung des ROC_stable wird auch der ROE in der stabilen Phase auf ein nachhaltiges Maß gedeckelt, da dauerhafte Überrenditen auf das Eigenkapital im Wettbewerb nicht aufrechtzuerhalten sind. Als Obergrenze dienen die Cost of Equity der stabilen Phase zuzüglich eines moderaten Aufschlags:  

$$ ROE_stable = MIN(ROE_historisch ; Cost of Equity_stable + 5 %) $$  

Damit wird sichergestellt, dass auch im eigenkapitalbasierten Pfad keine unrealistisch hohen Renditen in die Ewigkeitsphase fortgeschrieben werden.  

### 33 Equity Reinvestment Rate_stable - FCFE  
Analog zur stabilen Reinvestitionsrate im FCFF-Pfad beschreibt die stabile Equity Reinvestment Rate den Anteil des Nettoergebnisses, den ein Finanzunternehmen in der Reifephase einbehalten muss, um die stabile Wachstumsrate zu finanzieren. Sie ergibt sich konsistent aus Wachstum und Eigenkapitalrendite:  

$$ Equity Reinvestment Rate_stable = g_stable / ROE_stable $$ 

Der einbehaltene Teil finanziert das künftige Wachstum, der verbleibende Teil steht für Ausschüttungen (Dividenden, Rückkäufe) zur Verfügung.  

### 34 Terminal Value  
Der Terminal Value beschreibt den Unternehmenswert nach dem expliziten Prognosezeitraum und fasst alle zukünftigen Cashflows zusammen, die darüber hinaus entstehen. Er ist ein zentraler Bestandteil von DCF-Modellen und macht häufig einen großen Teil des Gesamtunternehmenswerts aus. Zur Bestimmung gibt es zwei gängige Ansätze: den Liquidationswert und den Fortführungswert. Beim Liquidationswert wird angenommen, dass das Unternehmen nach dem Prognosezeitraum aufgelöst und seine Vermögenswerte verkauft werden. Der deutlich häufigere Ansatz ist jedoch das Fortführungsmodell, bei dem das Unternehmen als „going concern“ weitergeführt wird und die Cashflows mit einer konstanten ewigen Wachstumsrate wachsen:  

$$ Terminal Value=  (Cashflow(n+1))/(WACC-Wachstumsrate) $$  

Dabei muss die Wachstumsrate nachhaltig sein und darf langfristig nicht über dem Wachstum der Gesamtwirtschaft liegen. Außerdem müssen Risiko (WACC im FCFF-Pfad bzw. Cost of Equity im FCFE-Pfad) und Reinvestitionen in der stabilen Phase konsistent angepasst werden, da Wachstum nur durch ausreichende Investitionen möglich ist. Der Terminal Value ist besonders bei Wachstumsunternehmen entscheidend, da er dort oft den größten Anteil am Unternehmenswert ausmacht. Genau wegen dieses hohen Anteils reagiert der berechnete Unternehmenswert empfindlich auf die im Terminal Value angesetzten Annahmen (WACC und g_stable); diese Sensitivität wird in Kapitel 9.3 anhand des Apple-Beispiels systematisch quantifiziert.  

### 35 Enterprise Value  
Der Enterprise Value (Unternehmenswert) bezeichnet den gesamten operativen Wert eines Unternehmens und gibt an, wie viel das Unternehmen unabhängig von seiner Finanzierungsstruktur wert ist. Er ergibt sich als Summe aller diskontierten Free Cashflows to Firm (FCFF) über den expliziten Prognosezeitraum zuzüglich des Barwerts des Terminal Value:  

$$ Enterprise Value = ∑〖(〖FCFF〗_t/(〖(1 + WACC)〗^t))  + Barwert(Terminal Value)〗$$  

Der Enterprise Value bildet die zentrale Zwischengröße in der DCF-Bewertung, da er den Wert des operativen Geschäfts für alle Kapitalgeber Eigen- und Fremdkapitalgeber, zusammenfasst. Um vom Enterprise Value zum Equity Value zu gelangen, werden anschließend die Schulden abgezogen und die liquiden Mittel hinzuaddiert. Im Unterschied zum Börsenwert (Market Cap) berücksichtigt der Enterprise Value damit die vollständige Kapitalstruktur eines Unternehmens.  

### 36 Equity Value  
Der Equity Value bezeichnet den Wert des Eigenkapitals eines Unternehmens und ergibt sich, indem vom Enterprise Value die Schulden abgezogen und vorhandene liquide Mittel wieder hinzuaddiert werden: 
Equity Value=Enterprise Value+Non operating Assets-Debt
Das Eigenkapital stellt dabei den Residualanspruch der Eigentümer dar, also den Teil des Unternehmenswerts, der nach Begleichung aller Verpflichtungen gegenüber Fremdkapitalgebern verbleibt. Es basiert auf den Cashflows, die den Eigenkapitalgebern zustehen, nachdem Zinsen, Tilgungen und Reinvestitionen berücksichtigt wurden. Im Unterschied zum Buchwert, der auf historischen Bilanzdaten basiert, ist für die Bewertung der Marktwert des Eigenkapitals entscheidend. Dabei spiegelt der Equity Value sowohl das operative Geschäftsrisiko als auch das zusätzliche finanzielle Risiko durch Verschuldung wider.  

### 37 Price per Share  
Der Price per Share beschreibt den theoretischen Wert einer einzelnen Aktie und stellt das Ergebnis der Unternehmensbewertung auf Aktienebene dar. Er wird berechnet, indem der Equity Value durch die Anzahl der ausstehenden Aktien geteilt wird:  

$$ Price per Share =EquityValue/(Shares Outstanding) $$ 

Der so ermittelte Wert repräsentiert den inneren Wert einer Aktie und bildet die Grundlage für den Vergleich mit dem aktuellen Marktpreis. Liegt der berechnete Price per Share über dem Marktpreis, deutet dies auf eine Unterbewertung hin, liegt er darunter, auf eine Überbewertung. Der Wert kann je nach Aktienklasse oder Stimmrechtsstruktur eines Unternehmens variieren.  

### 38 Cash & non-operating assets  
Cash & non-operating assets umfassen alle liquiden Mittel sowie Vermögenswerte, die nicht direkt zur operativen Geschäftstätigkeit eines Unternehmens beitragen, aber dennoch einen eigenständigen Wert besitzen. Dazu zählen insbesondere Bargeldbestände und marktgängige Wertpapiere sowie Beteiligungen an anderen Unternehmen. Diese Vermögenswerte werden in der Unternehmensbewertung gesondert betrachtet, da sie nicht im operativen Ergebnis (z. B. EBIT oder FCFF) enthalten sind und daher zusätzlich zum Unternehmenswert hinzugerechnet werden müssen.
Die Behandlung hängt vom Bewertungsmodell ab: In einem FCFF-Ansatz werden diese Werte zusätzlich zum operativen Unternehmenswert berücksichtigt, während sie in anderen Modellen bereits indirekt enthalten sein können. Zudem ist zwischen wertneutral angelegtem Cash (z. B. in kurzfristigen sicheren Anlagen) und ineffizient gehaltenem „idle cash“ zu unterscheiden. Insgesamt stellen Cash & non-operating assets einen wichtigen Korrekturposten dar, um vom operativen Unternehmenswert zum vollständigen Eigenkapitalwert zu gelangen.  

### 39 Debt  
Debt bezeichnet die verzinslichen Verbindlichkeiten eines Unternehmens gegenüber Fremdkapitalgebern und umfasst alle aufgenommenen Schulden, die einen festen Anspruch auf zukünftige Cashflows darstellen und unabhängig von der wirtschaftlichen Lage zurückgezahlt werden müssen. In der Unternehmensbewertung wird der Marktwert der Schulden vom Enterprise Value abgezogen, um den Equity Value zu bestimmen. Zudem spielen Schulden eine zentrale Rolle bei der Berechnung der Kapitalkosten, da sie durch den Steuervorteil der Zinszahlungen (Tax Shield) die Finanzierungskosten beeinflussen. Gleichzeitig erhöhen Schulden das finanzielle Risiko für Eigenkapitalgeber, da feste Zinsverpflichtungen bestehen. Daher müssen sie in einem ausgewogenen Verhältnis zum Eigenkapital betrachtet werden, um eine optimale Kapitalstruktur zu erreichen.  

### 40 Diluted Shares (verwässerte Aktienanzahl)  
Diluted Shares bezeichnet die Gesamtzahl der Aktien unter Berücksichtigung aller potenziell ausstehenden Wertpapiere, die in Aktien umgewandelt werden könnten, insbesondere Mitarbeiteroptionen, Wandelanleihen und Warrants. Sie ist damit größer als die Basic Shares Outstanding, welche nur die tatsächlich ausgegebenen Aktien zählt. Damodaran empfiehlt die Verwendung der verwässerten Aktienanzahl für die Berechnung des fairen Werts je Aktie, da sie den potenziellen Verwässerungseffekt auf bestehende Aktionäre abbildet. Im vorliegenden Modell wird die verwässerte Aktienanzahl als praktikable Näherung verwendet (vgl. Damodaran, The Little Book of Valuation, 2024).  

### 41 Fremdkapitalquote_stable
Die Fremdkapitalquote_stable bezeichnet den Fremdkapitalanteil, der in der stabilen Phase in den WACC_stable und damit in die Terminal-Value-Berechnung eingeht. Anders als im expliziten Prognosezeitraum wird sie nicht aus der aktuellen Kapitalstruktur fortgeschrieben, sondern nach Damodaran auf den Branchendurchschnitt angehoben. Reife Unternehmen sind weniger riskant und verfügen über stabilere Cashflows, wodurch sie typischerweise einen höheren Fremdkapitalanteil tragen können; analog zur Anpassung des Beta in Richtung 1,0 konvergiert damit auch die Kapitalstruktur zu einem für die Branche typischen Niveau (am Beispiel von 3M hebt Damodaran die Quote von 8,48 % auf den Branchendurchschnitt von 20 % an; vgl. Damodaran, The Little Book of Valuation, 2024). Der Branchendurchschnitt wird im Modell marktwertbasiert (Debt / (Market Cap + Debt)) aus den Unternehmen desselben Sektors als Median berechnet. Der Median wird bewusst dem wertgewichteten Durchschnitt vorgezogen, da er in einem automatisierten Modell robust gegenüber einzelnen verschuldeten Unternehmen ist; liegen zu wenige Vergleichsunternehmen vor, greift ersatzweise ein typspezifischer Standardwert. Die Eigenkapitalquote der stabilen Phase ergibt sich als Komplement (Eigenkapitalquote_stable = 1 − Fremdkapitalquote_stable).  

<br>  

## 4 Unternehmenstypen nach Damodaran  
Die in Kapitel 2 erarbeiteten Werttreiber, Wachstum, Profitabilität, Reinvestition und Risiko, entwickeln sich je nach Unternehmensphase grundlegend unterschiedlich. Damodaran unterscheidet Unternehmen anhand ihres Entwicklungsstadiums im Lebenszyklus, von jungen Wachstumsunternehmen mit negativen Cashflows bis hin zu schrumpfenden Unternehmen, bei denen der Restwert dominiert. Diese Einordnung ist kein rein theoretisches Konstrukt, sondern hat direkte Auswirkungen auf die Modellierung: Je nach Unternehmenstyp verschieben sich Wachstumsannahmen, Margenentwicklung und Reinvestitionsbedarf erheblich.
Neben den vier lebenszyklusbasierten Typen beschreibt Damodaran auch Cyclical Companies, Unternehmen, deren Ergebnisse stark mit dem Konjunkturzyklus schwanken, wie etwa Automobil- oder Stahlhersteller. Da die zuverlässige Erkennung dieses Typs voraussetzt, dass zyklische Schwankungen von strukturellen Trends unterschieden werden können, wird er im Modell nicht umgesetzt (siehe Kapitel 9.4).
Die nachfolgende Tabelle gibt einen Überblick über alle sechs Unternehmenstypen. Die Spalte „Bedingung" beschreibt die IF-Logik, anhand derer ein Unternehmen im Modell automatisch einem Typ zugeordnet wird.  

| Typ | Merkmale | Bewertungsfokus | Beispiel |  
|-----|----------|-----------------|----------|  
| Young Growth | Sehr hohes Umsatzwachstum, negatives EBIT, hohe Reinvestitionen, hohe Unsicherheit | Zukünftige Cashflows, Skalierbarkeit, Terminal Value, Failure Risk | Rivian Automotive |  
| Growth | Starkes Wachstum, steigende Margen, erste Profitabilität, hohe Reinvestitionen | Wachstumspotenzial, zukünftige Margen, nachhaltige Cashflows | NVIDIA |  
| Mature | Stabile Umsätze, hohe Margen, positive Cashflows, geringes Risiko | Nachhaltige Cashflows, Kapitalallokation, DCF | Apple |  
| Declining | Sinkende Umsätze, schrumpfende Margen, geringe Reinvestitionen | Restwert, Liquidationswert, Distress-Risiko | Intel |  
| Financial | Stark reguliert, Schulden als „Rohstoff“, Ertrag aus Zinsmarge und Provisionen | FCFE oder DDM statt FCFF, normalisierte Gewinne | JPMorgan |  
| Cyclical (nicht im Modell umgesetzt) | Stark schwankende Umsätze und Gewinne, konjunkturabhängig | FCFE, Dividenden, ROE | BMW |  

Die Zuordnung eines Unternehmens zu einem Unternehmenstyp erfolgt im Modell automatisch über eine mehrstufige IF-Abfrage. Die folgende Tabelle zeigt die zugrundeliegende Bedingungslogik je Typ sowie konkrete Kennzahlen eines Beispielunternehmens, das die jeweiligen Bedingungen erfüllt. Die Schwellenwerte orientieren sich an den in Kapitel 3 definierten Kriterien nach Damodaran.  

| Typ | Abgrenzungslogik | Rev. Growth | EBIT-Marge | Beta | FCFF | Unternehmen |  
|-----|------------------|-------------|------------|------|------|-------------|  
| Young Growth | Rev. Growth > 20% AND EBIT < 0 | +27% | -93% | 2,8 | negativ | Rivian |  
| Growth | Rev. Growth > 10% AND EBIT > 0 | +122% | +54,7% | 1,7 | Positiv | NVIDIA |  
| Mature | 0% ≤ Rev. Growth ≤ 10% AND FCFF > 0 | +2% | 31,5% | 1,2 | Positiv | Apple |  
| Declining | Rev. Growth < 0% | -2% | -36,5% | 1,0 | Negativ | Intel |  
| Financial | Sector = Financial | - | - | - | - | JPMorgan |  

Die Klassifikation erfüllt im Modell zwei Funktionen: Die Branchenzugehörigkeit (Financial vs. nicht-financial) steuert die Wahl des Bewertungspfads, Finanzunternehmen werden über den FCFE-Pfad bewertet (Kapitel 5.2), alle übrigen über den FCFF-Pfad (Kapitel 5.1). Die lebenszyklusbasierte Einordnung (Young Growth, Growth, Mature, Declining) dient darüber hinaus der Interpretation der Bewertungsergebnisse und der Einschätzung der Modellgrenzen in Kapitel 9. Dass diese Logik zuverlässig funktioniert, zeigt die folgende Validierung: Um die Klassifikationslogik über Apple und QUALCOMM hinaus zu überprüfen, wurden vier weitere Unternehmen aus dem S&P 500 manuell getestet. Alle Kennzahlen beziehen sich auf das Geschäftsjahr FY2024 und stammen aus der Financial Modeling Prep API (vgl. Financial Modeling Prep). Microsoft (MSFT) weist in FY2024 ein Umsatzwachstum von 15,7 % und ein positives EBIT auf, gemäß der IF-Logik (Rev. Growth > 10 % AND EBIT > 0) klassifiziert das Modell Microsoft korrekt als Growth Company. Dies ist inhaltlich plausibel: Microsoft wächst durch Azure und AI-Dienste strukturell stärker als ein typisches Mature-Unternehmen und reinvestiert entsprechend. Nvidia (NVDA) mit einem Umsatzwachstum von 122 % und positivem EBIT erfüllt dieselbe Bedingung und wird ebenfalls als Growth klassifiziert – korrekt, da Nvidia trotz enormer Profitabilität noch stark in Kapazitäten investiert. Rivian Automotive (RIVN) mit negativem EBIT und hohem Umsatzwachstum wird korrekt als Young Growth eingestuft – konsistent mit der Einordnung in Tabelle 4.1, die Rivian bereits als Referenzbeispiel für diesen Typ nennt. Intel (INTC) schließlich, mit negativem Umsatzwachstum in FY2024, fällt unter die Declining-Bedingung (Rev. Growth < 0 %) – ebenfalls konsistent mit der Klassifikation in Tabelle 4.1. Alle vier Klassifikationen entsprechen der erwarteten Einordnung und bestätigen, dass die IF-Logik auch außerhalb der Hauptbeispiele zuverlässig funktioniert. Die genannten Wachstumsraten und EBIT-Werte entstammen den FY2024-Abschlüssen der jeweiligen Unternehmen, bezogen über FMP (vgl. Financial Modeling Prep; Stand: 08.04.2026).  

<br>  

## 5 DCF-Bewertung  
Dieses Kapitel beschreibt den vollständigen Ablauf einer DCF-Bewertung nach Damodaran als allgemeines Rezept – ohne konkrete Unternehmenszahlen. Ziel ist es, den Rechenweg so darzustellen, dass er auf jedes börsennotierte Unternehmen angewendet werden kann. Die Durchführung am konkreten Beispiel Apple erfolgt in Kapitel 7. Der Bewertungsweg hängt dabei von der Branchenzugehörigkeit ab: Für nicht-finanzielle Unternehmen wird FCFF verwendet (5.1), für Finanzunternehmen FCFE (5.2). Die automatische Zuordnung erfolgt auf Basis der in Kapitel 4 definierten IF-Logik.  

### 5.1 Bewertung nicht finanzieller Unternehmen (FCFF)  
Ergibt die Klassifikation, dass es sich um ein nicht-finanzielles Unternehmen handelt (Sector ≠ Financial), wird es über den FCFF-Pfad bewertet. Dieser Ansatz bildet den Standardfall des Modells und gilt für alle Unternehmen außerhalb des Finanzsektors. Bewertungsgröße ist der Free Cashflow to Firm (FCFF), der den Kapitalgebern insgesamt zur Verfügung steht und mit den gewichteten Kapitalkosten (WACC) diskontiert wird; das Ergebnis ist zunächst der Enterprise Value, aus dem über die Korrektur um nicht-operatives Vermögen und Schulden der Equity Value und schließlich der faire Aktienkurs abgeleitet wird. Die folgenden Abschnitte zeigen den hierfür erforderlichen Rechenweg in fünf Schritten: von der Erhebung der Rohdaten über die Eigenberechnung der Kennzahlen und die Projektion der Cashflows bis zur Terminal-Value-Berechnung und der Ableitung des fairen Aktienwertes. Die Durchführung am konkreten Beispiel Apple folgt in Kapitel 7.  

#### 5.1.1 Rohdaten erheben  
Den Ausgangspunkt bilden historische Finanzdaten aus der Gewinn- und Verlustrechnung, der Bilanz und dem Cashflow-Statement. Benötigt werden mindestens die Werte des letzten abgeschlossenen Geschäftsjahres sowie für die ROC-Berechnung, die Bilanzwerte des Vorjahres. Die folgende Tabelle zeigt die benötigten Eingabegrößen.  

| Kennzahl | Verwendung |  
|----------|------------|  
| Revenue (t und t-1) | Historisches Umsatzwachstum g |  
| EBIT / Operating Income | After-Tax EBIT, Wachstum, FCFF |  
| Income Tax Expense | Effektiver Steuersatz t |  
| Income Before Tax | Effektiver Steuersatz t |  
| Interest Expense (brutto) | Zinsdeckungsgrad ICR |  
| CapEx | Netto-Reinvestition |  
| Depreciation & Amortization (D&A) | Netto-Reinvestition |  
| Δ Working Capital | Netto-Reinvestition |  
| BV Eigenkapital (t und t-1) | Invested Capital |  
| Total Debt (t und t-1) | Invested Capital, WACC |  
| Cash & Equivalents (t und t-1) | Invested Capital, Equity Value |  
| Market Capitalization | WACC-Gewichtung |  
| Beta (levered) | Cost of Equity (CAPM) |  
| Risikofreier Zinssatz (Risk-Free Rate) | CAPM, g_stable-Deckelung |  
| Equity Risk Premium (ERP) | CAPM |  
| Long-Term Investment | Nicht-operatives Vermögen |  
| Short-Term Investment | Nicht-operatives Vermögen |  

#### 5.1.2 Kennzahlen berechnen  
Aus den Rohdaten werden alle für das Modell notwendigen Kennzahlen abgeleitet. Diese Eigenberechnungen bilden die Grundlage für die spätere Projektion. Die Formeln entsprechen unmittelbar den Definitionen aus Kapitel 3.  

| Kennzahl | Formel | Bedeutung |  
|----------|--------|-----------|  
| Steuersatz | $$\frac{\text{Tax Expense}}{\text{Income Before Tax}}$$ | Effektiver Steuersatz; bereinigt EBIT um Steuerlast |  
| Invested Capital (t-1) | $$\text{BV Equity}_{t-1} + \text{Debt}_{t-1} - \text{Cash}_{t-1}$$ | Eingesetztes Kapital des Vorjahres als ROC-Basis |  
| After-Tax EBIT | $$\text{EBIT} \cdot (1 - \text{Steuersatz})$$ | Operatives Ergebnis nach Steuern; schuldenfreie Sicht |  
| ROC | $$\frac{\text{After-Tax EBIT}}{\text{Invested Capital}_{t-1}}$$ | Kapitalrendite; Effizienz des eingesetzten Kapitals |  
| Netto-Reinvestition | $$\text{CapEx} - \text{D/A} + \Delta \text{Working Capital}$$ | Tatsächlich gebundenes Kapital für künftiges Wachstum |  
| Reinvestitionsrate | $$\frac{\text{Reinvestition}}{\text{After-Tax EBIT}}$$ | Anteil des Gewinns, der reinvestiert wird |  
| FCFF (Basisjahr) | $$\text{After-Tax EBIT} \cdot (1 - \text{Reinvestitionsrate})$$ | Freier Cashflow; Ausgangswert der Projektion |  
| Fundamentales Wachstum g | $$\text{Reinvestitionsrate} \cdot \text{ROC}$$ | Nachhaltiges Wachstum als Ankerpunkt |  
| Historisches Umsatzwachstum g | $$\frac{\text{Revenue}_t - \text{Revenue}_{t-1}}{\text{Revenue}_{t-1}}$$ | Historisches Wachstum als Ankerpunkt |  
| Cost of Equity | $$\text{Risk-Free Rate} + \beta \cdot ERP$$ | Mindestrendite der Eigenkapitalgeber (CAPM) |  
| ICR | $$\frac{\text{EBIT}}{\text{Zinsaufwand}}$$ | Zinsdeckungsgrad; Basis für synthetisches Rating |  
| Default Spread | Damodaran ICR-Tabelle | Kreditrisikoaufschlag abhängig von ICR-Klasse |  
| Cost of Debt | $$(\text{Risk-Free Rate} + \text{Default Spread}) \cdot (1 - \text{Steuersatz})$$ | Fremdkapitalkosten nach Steuern |  
| Eigenkapitalquote | $$\frac{\text{Market Cap}}{\text{Market Cap} + \text{Debt}}$$ | Berechnung WACC |  
| Fremdkapitalquote | $$1 - \text{Eigenkapitalquote}$$ | Berechnung WACC |  
| WACC | $$\text{EK-Quote} \cdot \text{Cost of Equity} + \text{FK-Quote} \cdot \text{Cost of Debt}$$ | Gewichteter Diskontierungszinssatz (Marktwerte) |  
| g_stable | $$\min(\text{Risk-Free Rate}, g_{\text{fundamental}})$$ | Ewige Wachstumsrate; gedeckelt durch risikofreien Zins |  
| ROC_stable | $$\min(\text{ROIC}, \text{WACC} + 5\%)$$ | Kapitalrendite in der stabilen Phase |  
| Reinvestitionsrate_stable | $$\frac{g_{\text{stable}}}{\text{ROC}_{\text{stable}}}$$ | Reinvestitionsrate in der stabilen Phase |  
| Fremdkapitalquote_stable | Median der Marktwert-FK-Quoten Debt / (Market Cap + Debt) der Sektor-Peers (Branchendurch-schnitt) | FK-Anteil der stabilen Phase; auf Branchenniveau angehoben (nach Damodaran) |  
| Cost of Equity_stable | $$\text{Risk-Free Rate} + \beta_{\text{stable}} \cdot ERP \; (\beta=1{,}0)$$ | Eigenkapitalkosten der stabilen Phase |  
| WACC_stable | $$\text{EK-Quote} \cdot \text{Cost of Equity} + \text{FK-Quote} \cdot \text{Cost of Debt}$$ | WACC der stabilen Phase |  
| Nicht-operatives Vermögen | $$\text{Cash} + \text{Short-Term Investments} + \text{Long-Term Investments}$$ | Später zum Equity Value addiert |  

#### 5.1.3 Cashflows über den Prognose Zeitraum projiziert  
Die Projektion erstreckt sich über einen expliziten Prognosezeitraum von zehn Jahren. Wachstumsrate und Reinvestitionsrate konvergieren dabei linear von ihren historischen Ausgangswerten auf die stabilen Endwerte. Damodaran empfiehlt einen expliziten Prognosehorizont von zehn Jahren als Standardannahme, da jenseits dieses Zeitraums Prognosen zu unsicher werden und der Terminal Value die Bewertung zunehmend dominiert. Für Unternehmen in frühen Wachstumsphasen kann ein längerer Horizont von bis zu 15 Jahren angemessen sein, um die Konvergenz zur stabilen Phase realistisch abzubilden; im vorliegenden Modell wird einheitlich ein Zehnjahreszeitraum verwendet (vgl. Damodaran, The Little Book of Valuation, 2024). Für jedes Prognosejahr t (t = 1 bis 10) werden die folgenden Größen berechnet:  

| Größe | Formel |  
|------|--------|  
| Revenue_t | $$\text{Revenue}_{t-1} \cdot (1 + g_t)$$ |  
| EBIT_t | $$\text{Revenue}_t \cdot \text{operative Marge (konstant)}$$ |  
| After-Tax EBIT_t | $$\text{EBIT}_t \cdot (1 - \text{Steuersatz})$$ |  
| Reinvestitionsrate_t | Linear konvergierend: $$\text{Reinvestitionsrate}_{Basis} \rightarrow \text{Reinvestitionsrate}_{stable}$$ |  
| Reinvestition_t | $$\text{AfterTax EBIT}_t \cdot \text{Reinvestitionsrate}_t$$ |  
| FCFF_t | $$\text{AfterTax EBIT}_t \cdot (1 - \text{Reinvestitionsrate}_t)$$ |  
| Diskontfaktor_t | $$ (1 + \text{WACC})^t $$ |  
| PV(FCFF_t) | $$ \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} $$ |  

Wachstumsrate und Reinvestitionsrate werden linear interpoliert: Im ersten Jahr starten sie beim historischen Ausgangswert, im zehnten Jahr haben sie den stabilen Zielwert erreicht. Formal erfolgt diese Konvergenz über eine lineare Interpolation zwischen dem historischen Ausgangswert (Start) und dem stabilen Zielwert (Ziel). Für jedes Prognosejahr t (t = 1 … 10) gilt:  

$$ Wert_t  = Start + (Ziel - Start) ×(t/10) $$ 

Im Jahr t = 10 entspricht der Wert damit exakt dem stabilen Zielwert, während er in den Zwischenjahren gleichmäßig anwächst. Diese Konvergenz wird sowohl auf die Reinvestitionsrate als auch auf die Wachstumsrate angewendet und bildet die schrittweise Reifung des Unternehmens ab, ohne einen abrupten Sprung in die stabile Phase zu unterstellen. Beispielhaft konvergiert die Reinvestitionsrate von Apple von ihrem Ausgangswert (−6,04 %) linear auf den stabilen Zielwert (14,95 %); im fünften Prognosejahr ergibt sich so ein Zwischenwert von 4,46 % (siehe Tabelle 7.3).
Die Diskontierung erfolgt im Modell mit ganzzahligem Periodenindex t, das heißt unter der Annahme, dass die Cashflows jeweils am Jahresende anfallen (Diskontfaktor (1 + WACC) ^t). Auf die in der Praxis ebenfalls gebräuchliche Jahresmitten-Annahme (mid-year convention), bei der Cashflows in der Periodenmitte angesetzt und entsprechend mit t − 0,5 diskontiert werden, wird bewusst verzichtet. Sie würde den Unternehmenswert geringfügig erhöhen, erschwert jedoch die Nachvollziehbarkeit und ist für den hier verfolgten regelbasierten Vergleichsansatz nicht erforderlich; die Jahresend-Konvention stellt die konservativere und transparentere Variante dar.  


#### 5.1.4	Terminal Value Berechnung  
Nach dem expliziten Prognosezeitraum wird der Unternehmenswert als ewige Rente zusammengefasst. Grundlage ist der FCFF des elften Jahres, der auf Basis der stabilen Kennzahlen fortgeschrieben wird. Als Diskontierungssatz dient der WACC der stabilen Phase, da ein reifes Unternehmen ein anderes Risikoprofil aufweist als in der Wachstumsphase.  

| Größe | Formel |  
|------|--------|  
| FCFFₙ₊₁ | $$\text{AfterTax EBIT}_{n+1} \cdot (1 - \text{Reinvestment Rate}_{stable})$$ |  
| After-Tax EBITₙ₊₁ | $$\text{AfterTax EBIT}_n \cdot (1 + g_{stable})$$ |  
| Terminal Value (TV) | $$\frac{\text{FCFF}_{n+1}}{\text{WACC}_{stable} - g_{stable}}$$ |  
| PV (Terminal Value) | $$\frac{\text{Terminal Value}}{(1 + \text{WACC})^{10}}$$ |  

#### 5.1.5	Enterprise Value und fairen Aktienkurs  
Aus den diskontierten Cashflows und dem Barwert des Terminal Value ergibt sich der Enterprise Value. Durch Addition der nicht-operativen Vermögenswerte und Abzug der Schulden folgt der Equity Value. Geteilt durch die Anzahl der ausstehenden Aktien ergibt sich der faire Aktienkurs, der mit dem aktuellen Marktpreis verglichen wird.  

| Schritt | Formel |  
|--------|--------|  
| Summe PV (FCFF) J1–J10 | $$\sum_{t=1}^{10} \text{PV(FCFF}_t)$$ |  
| + PV (Terminal Value) | $$\frac{\text{Terminal Value}}{(1 + \text{WACC})^{10}}$$ |  
| = Enterprise Value (EV) | $$\sum \text{PV(FCFF)} + \text{PV(TV)}$$ |  
| + Nicht-operative Vermögen | $$\text{Cash} + \text{kurzfristige + langfristige Wertpapiere}$$ |  
| − Total Debt | $$\text{Gesamte verzinsliche Verbindlichkeiten}$$ |  
| = Equity Value | $$EV + \text{Nicht-operatives Vermögen} - \text{Debt}$$ |   
| ÷ Diluted Shares | $$\frac{\text{Equity Value}}{\text{verwässerte Aktienanzahl}}$$ |  
| = Fairer Wert je Aktie | $$\frac{\text{Equity Value}}{\text{verwässerte Aktienanzahl}}$$ |  
| Vergleich | Fairer Wert vs. aktueller Marktpreis → Unter-/Überbewertung |  

<br>

### 5.2	Bewertung von Finanzunternehmen (FCFE)  
Ergibt die Klassifikation, dass es sich um ein Finanzunternehmen handelt (Sector = Financial), greift der zuvor beschriebene FCFF-Ansatz nicht. Bei Banken, Versicherern und Finanzdienstleistern sind Zinsen keine Finanzierungs-, sondern operative Größen, und zentrale Treiber wie Reinvestition, investiertes Kapital und WACC lassen sich nicht sinnvoll abgrenzen. Damodaran empfiehlt für diese Unternehmen einen eigenkapitalbasierten Ansatz: Statt des FCFF wird der Free Cashflow to Equity (FCFE) ermittelt und mit den Cost of Equity nicht dem WACC diskontiert; das Ergebnis ist unmittelbar der Equity Value, ohne den Umweg über den Enterprise Value. Die folgenden Abschnitte zeigen den hierfür erforderlichen Rechenweg. Damit verfügt das Modell über zwei spezifizierte Bewertungspfade: Die Klassifikation steuert, ob ein Unternehmen über den FCFF- oder den FCFE-Pfad bewertet wird (siehe Kapitel 6). Der FCFE-Pfad ist im vor-liegenden WI-Projekt vollständig konzipiert; ein vollständiges Rechenbeispiel folgt in Kapitel 8. Die technische Implementierung, einschließlich der Anbindung der für eine präzise Bankbewertung nötigen Datenquellen, da zentrale regulatorische Kapitalgrößen über die FMP-API nur eingeschränkt verfügbar sind, erfolgt im nachfolgenden Praxisprojekt.  

#### 5.2.1	Rohdaten erheben  
Die FCFE-Bewertung benötigt einen reduzierten Rohdatensatz: Anstelle von EBIT, CapEx, D&A und Working Capital sind Net Income, Buchwert-Eigenkapital und Dividenden die zentralen Eingabegrößen. Beta, risikofreier Zins, ERP, Aktienanzahl und Aktienkurs werden identisch wie im FCFF-Pfad bezogen.  

| Kennzahl | Verwendung |  
|----------|------------|  
| Net Income (t und t-1) | FCFE-Ausgangsgröße; Basis für ROE |  
| Total Stockholders Equity (t und t-1) | Equity Reinvestment; ROE-Berechnung |  
| Dividends Paid | Payout Ratio (DDM-Alternative); Vorzeichen umkehren |  
| Beta (levered) | Cost of Equity (CAPM) – identisch mit FCFF-Pfad |  
| RiskFree Rate | CAPM; g_stable-Deckelung; FMP gibt % → /100 |  
| Equity Risk Premium (ERP) | CAPM – identisch mit FCFF-Pfad |  
| Diluted Shares | Wert je Aktie |  
| Aktienkurs | Marktpreisvergleich |  

#### 5.2.2 Kennzahlen berechnen  
Aus den Rohdaten werden alle FCFE-spezifischen Kennzahlen abgeleitet. ROE ersetzt ROC, Equity Reinvestment ersetzt die Netto-Reinvestition, und der FCFE ersetzt den FCFF als Ausgangswert der Projektion. Der einzige Diskontsatz ist der Cost of Equity – der WACC entfällt vollständig.  

| Kennzahl | Formel | Bedeutung |  
|----------|--------|-----------|  
| Return on Equity (ROE) | (Net Income_t) / (BV Equity_(t-1)) | Eigenkapitalrendite; ersetzt ROC im FCFF-Modell |  
| Equity Reinvestment | BV Equity_t − BV Equity_(t-1) | Einbehaltenes Kapital; ersetzt Netto-Reinvestition |  
| Equity Reinvestment Rate | (Equity Reinvestment) / (Net Income_t) | Einbehaltungsquote; ersetzt Reinvestitionsrate |  
| FCFE (Basisjahr) | Net Income_t − Equity Reinvestment | Freier Cashflow an Eigenkapitalgeber; ersetzt FCFF |  
| Fund. Wachstum g | Equity Reinvestment Rate × ROE | Nachhaltiges Wachstum (analog g = RR × ROC) |  
| Payout Ratio | (Dividends Paid) / (Net Income_t) | Ausschüttungsquote (DDM-Alternative) |  
| Cost of Equity r_E | RiskFree Rate + β × ERP | Diskontierungssatz – ersetzt WACC vollständig |  
| g_stable | MIN(RiskFree Rate; g_fundamental) | Ewige Wachstumsrate; gedeckelt durch risikofreien Zins |  
| ROE_stable | MIN(ROE; RiskFree Rate_stable + 5%) | Normalisierte Eigenkapitalrendite der stabilen Phase |  
| Equity Reinvestment Rate_stable | g_stable / ROE_stable | Stabile Einbehaltungsquote |  
| Cost of Equity_stable | RiskFree Rate + β_stable × ERP (β → 1,0) | Eigenkapitalkosten der stabilen Phase |  

### 5.2.3	Cashflow über den Prognosezeitraum  
Analog zum FCFF-Pfad erstreckt sich die Projektion über einen expliziten Prognosezeitraum von zehn Jahren. Net Income wird mit dem fundamentalen Wachstum g fortgeschrieben, die Equity Reinvestment Rate konvergiert linear auf ihren stabilen Ziel-wert. Diskontiert wird mit dem Cost of Equity r_E, nicht mit dem WACC.  

| Größe | Formel |  
|-------|--------|  
| Net Income_t | Net Income_(t-1) × (1 + g_t) |  
| Equity Reinvestment Rate_t | linear interpoliert von RR_start auf RR_stable |  
| Equity Reinvestment_t | Net Income_t × Equity Reinvestment Rate_t |  
| FCFE_t | Net Income_t − Equity Reinvestment_t |  
| Diskontfaktor_t | 1 / (1 + Cost of Equity)^t |  
| PV(FCFE_t) | FCFE_t × Diskontfaktor_t |  

### 5.2.4 Terminal Value Berechnung (FCFE)  
Nach dem expliziten Prognosezeitraum wird der Restwert als ewige Rente auf Eigenkapitalebene bestimmt. Grundlage ist der FCFE des elften Jahres, fortgeschrieben mit den stabilen Kennzahlen und diskontiert mit dem Cost of Equity der stabilen Phase.  

| Größe | Formel |  
|-------|--------|  
| FCFE_n+1 | Net Income_n × (1 + g_stable) × (1 - Equity Reinvestment Rate_stable) |  
| Terminal Value (TV) | FCFE_(n+1) / (Cost of Equity_stable - g_stable) |  
| PV (Terminal Value) | Terminal Value / (1 + Cost of Equity_stable)^10 |  

### 5.2.5 Ableitung des fairen Aktienwertes  
Die Ableitung des fairen Wertes folgt derselben zweiphasigen Logik wie im FCFF-Pfad (Wachstumsphase plus Terminal Value), diskontiert jedoch durchgängig mit dem Cost of Equity. Entscheidend ist, dass der Equity Value direkt resultiert – es gibt keinen Enterprise Value und keinen anschließenden Debt-Abzug.  

| Schritt | Formel |  
|--------|--------|  
| Summe PV(FCFE) J1–J10 | ∑ (FCFE_t) / (1 + Cost of Equity)^t |  
| + PV (Terminal Value) | ((FCFE_(n+1)) / (Cost of Equity_stable - g_stable)) / (1 + Cost of Equity_stable)^10 |  
| = Equity Value | Direkt – kein Enterprise Value, kein Debt-Abzug |  
| ÷ Diluted Shares | Equity Value / Verwässerte Aktienanzahl |   
| = Fairer Wert je Aktie | Vergleich mit Marktpreis → unter-/überbewertet |  

<br> 

## 6 Unternehmensanalyse und Datenbasis  
Das in Kapitel 7 beschriebene Bewertungsmodell steht und fällt mit der Qualität seiner Eingabedaten. Dieses Kapitel beschreibt daher, wie die benötigten Finanzdaten bezogen, strukturiert, gespeichert und verarbeitet werden. Es legt damit die technische Grundlage für die automatisierte Umsetzung des Modells. Der Nutzer gibt lediglich ein Börsen-Kürzel (sogenanntes Ticker-Symbol, z. B. AAPL für Apple) ein, woraufhin alle benötigten Rohdaten automatisch geladen, alle Kennzahlen berechnet und eine vollständige DCF-Bewertung durchgeführt wird.
Dabei stehen drei Prinzipien im Vordergrund: Aktualität der Datenbasis durch einen strukturierten Aktualisierungsmechanismus, Konsistenz der Datenstrukturen durch eine klare Trennung von Rohdaten und berechneten Kennzahlen sowie Reproduzierbarkeit aller Berechnungsschritte durch die Historisierung von Analyseergebnissen.
Als Beispielunternehmen für die Bewertung wurde Apple Inc. (AAPL) gewählt. Die Wahl begründet sich in mehreren Faktoren: Apple ist eines der bekanntesten und meistanalysierten Unternehmen weltweit, verfügt über eine vollständige und konsistente Datenlage über viele Geschäftsjahre und wird von FMP lückenlos abgedeckt. Als reifes, profitables Unternehmen mit stabilen Cashflows entspricht Apple dem Unternehmenstyp "Mature Company" nach Damodarans Klassifikation – also genau dem Typ, für den der FCFF-basierte DCF-Ansatz am unmittelbarsten anwendbar ist. Darüber hinaus ermöglicht der Vergleich des berechneten fairen Werts mit dem tatsächlichen Marktpreis eine gut nachvollziehbare Einschätzung der Modellergebnisse. Apple dient damit als Referenzbeispiel zur Illustration der Methodik – das Modell ist grundsätzlich auf jedes börsennotierte Unternehmen anwendbar, das die Klassifikationskriterien erfüllt.
Investment Story: Apple
Nach Damodaran basiert jede Bewertung auf einer konsistenten Investment Story. Für Apple lässt sie sich wie folgt zusammenfassen: Apple ist kein reines Hardware-Unternehmen mehr, sondern ein Plattform-Konzern, dessen Wert zunehmend durch das Services-Segment getrieben wird. Die Services-Umsätze (App Store, iCloud, Apple Pay) wachsen jährlich zweistellig bei Bruttomargen von über 70 %, deutlich höher als das Hardware-Geschäft. Das Ergebnis ist ein Unternehmen mit moderatem Umsatzwachstum (ca. 2 % in FY2024), aber einem Free Cashflow to Firm von rund 99 Mrd. USD, hoher Kundenbindung durch das geschlossene Ökosystem und geringer Kon-junkturabhängigkeit. Diese Story ist konsistent mit der Einordnung als Mature Company und einem FCFF-basierten Bewertungsmodell.
Wie in Kapitel 2 angekündigt, wird der berechnete DCF-Wert abschließend anhand ausgewählter Marktmultiplikatoren plausibilisiert. Ziel ist nicht eine alternative Bewertung, sondern eine Einordnung: Ist das DCF-Ergebnis mit dem konsistent, was der Markt für vergleichbare Unternehmen zahlt? Die nachfolgende Tabelle zeigt das relevante Multiple für Apple im Vergleich zu ausgewählten Peers aus dem LargeCap-Technologiesegment (FY2024):  

| Unternehmen | KGV (P/E) | EV/EBITDA | EV/Sales | EBIT-Marge |  
|-------------|----------|-----------|----------|-------------|  
| Apple (AAPL) | 33,4x | 25,3x | 8,1x | 31,5 % |  
| Microsoft (MSFT) | 35,7x | 27,1x | 13,2x | 44,6 % |  
| Alphabet (GOOGL) | 23,5x | 16,8x | 6,1x | 32,3 % |  
| Sektor-Median (Tech) | ∼28x | ∼22x | ∼7x | ∼28 % |  

Apples KGV von 33,4x liegt leicht oberhalb des Sektormedian und nah an Microsoft, was den Premiumcharakter des Unternehmens widerspiegelt. Das EV/EBITDA von 25,3x liegt über dem Sektorschnitt, ist aber mit Blick auf die hohen Free-Cashflow-Renditen und das Services-Wachstum nachvollziehbar. Der berechnete DCF-Wert von 94,71$ unterschreitet den Marktpreis von 227,79 $ um rund 58%, Apple wird auf Basis der Modellannahmen damit als überbewertet eingestuft. Die Multiples-Einordnung zeigt zugleich, dass Apple gemessen an KGV und EV/EBITDA über dem Sektormedian gehandelt wird, also auch im Marktvergleich vergleichsweise hoch bewertet ist. Die hohe Markterwartung, die sich in diesen Multiples ausdrückt, ist mit den eher konservativen Annahmen des DCF-Modells (insbesondere dem moderaten stabilen Wachstum) nicht vollständig vereinbar. Die Abweichung zwischen DCF-Wert und Marktpreis ist somit kein Widerspruch, sondern verdeutlicht, dass der Markt für Apple ein optimistischeres Zukunftsszenario einpreist, als es das regelbasierte Modell unterstellt (vgl. GuruFocus; Statista).  

### 6.1 Datenbasis  
Die Durchführung der DCF-Bewertung erfordert verschiedene Datenkategorien, die unterschiedlichen Anforderungen hinsichtlich Aktualität, Granularität und Struktur unterliegen. Im Einzelnen handelt es sich um historische Fundamentaldaten zur Berechnung von Wachstumsraten und Kapitalrenditen, Bilanzpositionen auf Buchwertbasis zur Ermittlung des investierten Kapitals, Kapitalmarktdaten zur Berechnung der Eigenkapitalkosten sowie Cashflow-Daten für die Reinvestitionsberechnung. Hinzu kommen aktuelle Marktdaten für den Vergleich mit dem berechneten inneren Wert.
Alle benötigten Daten werden vollständig über die Financial Modeling Prep API (FMP) bezogen, einem Finanzdatenanbieter, der Unternehmenskennzahlen, Bilanzdaten und Marktdaten über standardisierte Schnittstellen (sogenannte API-Endpunkte) im JSON-Format bereitstellt. JSON ist ein weit verbreitetes Datenformat, das strukturierte Informationen als lesbaren Text überträgt und von Python direkt verarbeitet werden kann. Durch die Verwendung einer einheitlichen Datenquelle wird Datenkonsistenz sichergestellt und eine systematische Inkonsistenz zwischen verschiedenen Anbietern vermieden (vgl. Financial Modeling Prep) 
Die folgende Tabelle gibt einen Überblick über alle verwendeten Datenpunkte, ihre Quelle sowie relevante Hinweise zur Verarbeitung:  

| Name | FMP-Endpunkt | Hinweis |  
|------|-------------|---------|  
| Revenue (aktuell) | /stable/custom-discounted-cash-flow? | Letztes Geschäftsjahr |  
| Revenue (vorjahr) | /stable/custom-discounted-cash-flow? | Vorjahr für Wachstumsrate |  
| EBIT | /stable/custom-discounted-cash-flow |  |  
| Interest Expense | /stable/income-statement | Positiv eintragen |  
| Income Tax Expense | /stable/income-statement |  |  
| Income Before Tax | /stable/income-statement | Für Steuersatz Berechnung |  
| Depreciation & Amortisation | /stable/income-statement |  |  
| CapEx | /stable/cash-flow-statement | Vorzeichen umkehren |  
| Change Working Capital | /stable/cash-flow-statement | Vorzeichen umkehren |   
| BV Eigenkapital | stable/balance-sheet-statement-ttm | KEIN Marktwert |  
| Total Debt | /stable/custom-discounted-cash-flow? | Oder longTermDebt + shortTermDebt |  
| Cash & Equivalents | /stable/balance-sheet-statement |  |  
| Market Cap | /stable/search-exchange-variants | Aktueller Marktwert |  
| Aktueller Aktienkurs | /stable/search-exchange-variants | Für Marktpreisvergleich am Ende |  
| Beta | /stable/custom-discounted-cash-flow | Equity Beta (levered) |  
| Anzahl Aktien | /stable/shares-float |  |  
| Risikofreier Zins | /stable/custom-levered-discounted-cash-flow | FMP gibt % aus → /100 |  
| Short-Term Investments | /stable/balance-sheet-statement |  |  
| Long-Term Investments | /stable/balance-sheet-statement |  |   
| Net Income (t und t-1) | stable/cash-flow-statement |  |  
| Total Stockholders Equity (t und t-1) | /stable/balance-sheet-statement |  |  
| Net Dividends Paid | /stable/cash-flow-statement |  |  

### 6.2 Datenmodell  

#### 6.2.1 Anforderung an die Datenbankstrucktur  
Die Datenstrukturen der verschiedenen Quellen sind heterogen: Marktdaten wie der Aktienkurs ändern sich täglich, während Fundamentaldaten im Quartalstakt veröffentlicht werden. Darüber hinaus können einzelne Kennzahlen je nach Unternehmen und Zeitraum fehlen oder unterschiedlich strukturiert sein.
Aus diesem Grund wurde eine dokumentenorientierte NoSQL-Datenbank auf Basis von MongoDB gewählt. Eine NoSQL-Datenbank verzichtet auf ein starres tabellarisches Schema und erlaubt es, Datensätze flexibel und unterschiedlich strukturiert zu speichern – ähnlich wie eine Sammlung von JSON-Dokumenten statt einer Excel-Tabelle. Dies ist besonders vorteilhaft, weil die Anzahl und Struktur verfügbarer Finanzkennzahlen je nach Unternehmen variieren kann. Eine klassische relationale Datenbank (wie MySQL oder PostgreSQL) würde in diesem Kontext entweder eine aufwändige Normalisierung erfordern oder zu zahlreichen leeren Feldern (NULL-Werten) führen, was die Verarbeitungseffizienz erheblich einschränken würde (vgl. Banker et al., 2016).  


#### 6.2.2 Datenbankstruktur und Collections  
Die Datenbank trägt den Namen dcf_valuation_db und ist in vier logisch getrennte Collections unterteilt. Eine Collection ist das MongoDB-Äquivalent einer Tabelle – eine Sammlung gleichartiger Dokumente. Die Trennung dient der Übersichtlichkeit, erleichtert die gezielte Abfrage einzelner Datenbereiche und reduziert das Risiko ungewollter Inkonsistenzen zwischen Rohdaten und abgeleiteten Kennzahlen. Das Ticker-Symbol dient als gemeinsamer Referenzschlüssel über alle Collections hinweg.  

| Collection | Typ | Inhalt |  
|------------|-----|--------|  
| companies | Stammdaten | Ticker, Unternehmensname, Sector, Erstellungsdatum, letztes Update, Jahr |
| raw_data | Rohdaten (FMP) | Ticker, Revenue_t, Revenue_t-1, EBIT, Interest Expense, Income Tax Expense, Income Before Tax, CapEx, D&A, Δ Working Capital, BV Eigenkapital_t, BV Eigenkapital_t-1, Total Debt_t, Total Debt_t-1, Cash_t, Market Cap, Aktienkurs, Diluted Shares, Beta, Beta_stable, RiskFree Rate, ERP, Long-Term Investment, Short-Term Investments, Net Income_t, Net Income_t-1, Total Stockholders Equity_t, Total Stockholders Equity_t-1, Net Dividends Paid |  
| computed_inputs | Berechnete Daten | Ticker, Steuersatz, Invested Capital, After-Tax EBIT, ROC, Reinvestition, Reinvestitionsrate, FCFF, g, g_historisch, CAPM, ICR, Default Spread, Cost of Debt, Eigenkapitalquote, Fremdkapitalquote, WACC, g_stable, ROC_stable, Reinvestmentrate_stable, WACC_stable, nicht-op. Vermögen, Unternehmenstyp, Return on Equity, Return on Equity_stable, Equity Reinvestment, Equity Reinvestment Rate, Equity Reinvestment Rate_stable, FCFE, Payout Ratio, Cost of Equity, Cost of Equity_stable, Rremdkapitalquote_stable |  
| dcf_results | Analyseergebnisse | Ticker, Unternehmenstyp, Price per Share, Marktpreis, Differenz (absolut/%), Unterbewertung (bool), Investieren (ja/nein), Berechnungszeitpunkt |  


<img width="773" height="623" alt="image" src="https://github.com/user-attachments/assets/e13ed836-3c58-42a8-9b18-d6f21f03f64d" />  


#### 6.2.2.1 Collection: companies  
Die Collection companies enthält die Stammdaten aller analysierten Unternehmen und bildet das Ausgangsuniversum der Datenbank. Sie beschränkt sich bewusst auf reine Identifikationsmerkmale: das Ticker-Symbol als eindeutiger Identifikator, den vollständigen Unternehmensnamen sowie die Zeitstempel für Erstellung und letzte Aktualisie-rung.
Klassifikationsmerkmale wie der Unternehmenstyp werden in dieser Collection bewusst nicht gespeichert, da sie erst im Rahmen der Eigenberechnungen in Phase 2 des Verarbeitungsprozesses ermittelt werden. Eine vorzeitige Speicherung würde der konzeptionellen Trennung von Rohdaten und berechneten Größen widersprechen.  

#### 6.2.2.2	Collection: raw_data  
Die Collection raw_data enthält ausschließlich Rohdaten, die direkt über die FMP-API bezogen werden. Es werden bewusst keine Eigenberechnungen in dieser Collection gespeichert, um eine klare Trennung zwischen externen Eingabedaten und intern berechneten Größen zu gewährleisten. Dies erhöht die Nachvollziehbarkeit und ermöglicht es, Berechnungen bei geänderten Annahmen jederzeit reproduzierbar neu durchzuführen, ohne erneut auf die externe API zugreifen zu müssen.
Für die Berechnung historischer Durchschnittswerte werden die letzten fünf Geschäftsjahre herangezogen. Dieser Zeitraum entspricht einem vollständigen Wirtschaftszyklus und ist in der Finanzanalyse als Standardzeitraum für mittelfristige Wachstumsanalysen etabliert. Ein kürzerer Zeitraum wäre anfälliger für kurzfristige Einmaleffekte, ein längerer würde strukturelle Veränderungen im Geschäftsmodell verwischen.  

#### 6.2.2.3	Collection: computed_inputs  
Die Collection computed_inputs enthält alle Kennzahlen, die auf Basis der Rohdaten aus raw_data berechnet werden. Die bewusste Trennung dieser berechneten Größen von den Rohdaten dient mehreren Zwecken: Berechnungen können bei veränderten Annahmen gezielt angepasst werden, ohne die Rohdaten zu berühren. Die Verarbeitungsgeschwindigkeit bei nachgelagerten DCF-Berechnungen wird erhöht, da keine wiederholte Berechnung erforderlich ist. Außerdem ermöglicht das model_version-Feld eine lückenlose Nachvollziehbarkeit bei Formeländerungen. Die folgende Tabelle zeigt alle in dieser Collection gespeicherten Kennzahlen mit ihren Berechnungsformeln. Sie gliedert sich in drei Abschnitte: FCFF-spezifische Eigenberechnungen, FCFE-spezifische Kennzahlen für Finanzunternehmen sowie den beiden Pfaden gemeinsamen Unternehmenstyp.  

| Kennzahl | Formel |  
|----------|--------|  
| Steuersatz | (Tax Expense) / (Income Before Tax) |  
| Invested Capital | BV_Equity + Debt − Cash |  
| After-Tax EBIT | EBIT × (1 − Steuersatz) |  
| Return on Capital | (EBIT × (1 − t)) / Invested Capital |  
| Netto-Reinvestment | CapEx − D&A + Δ Working Capital |  
| Reinvestitionsrate | Netto-Reinvestment / AfterTax EBIT |  
| Wachstum g | Reinvestitionsrate × RoC |  
| Umsatzwachstum | (Revenue_t − Revenue_(t-1)) / Revenue_(t-1) |  
| Cost of Equity | RiskFree Rate + β × ERP |  
| Interest Coverage Ratio | EBIT / Zinsaufwand |  
| Synthetischer Default Spread | ICR basierte Tabelle nach Damodaran |  
| Cost of Debt (after-tax) | (RiskFree Rate + Default Spread) × (1 − t) |  
| Eigenkapitalquote | Market Cap / (Market Cap + Debt) |  
| Fremdkapitalquote | 1 − Eigenkapitalquote |   
| WACC | (E/V × Cost of Equity) + (D/V × Cost of Debt (1 − t)) |  
| g_stable | MIN(RiskFree Rate, g_fundamental) |  
| ROC_stable | MIN(ROC_historisch ; WACC + 5%) |  
| Reinvestmentrate_stable | g_stable / ROC_stable |  
| WACC_stable | (1 − Fremdkapitalquote_stable) × Cost of Equity_stable + Fremdkapitalquote × Cost of Debt after tax |  
| Cost of Equity (stabile Phase) | RiskFree Rate + β_stable × ERP |  
| Non-operating Assets | Cash + Short Term Investments + Long Term Investments |   
| ROE | (Net Income) / (BV Equity_(t-1)) |  
| Equity Reinvestment | BV Equity_t − BV Equity_(t-1) |  
| Equity Reinvestment Rate | Equity Reinvestment / Net Income |  
| FCFE (Basisjahr) | Net Income − Equity Reinvestment |  
| Fundamentales Wachstum g (FCFE) | Equity Reinvestment Rate × ROE |  
| Payout Ratio | Dividends Paid / Net Income |  
| g_stable (FCFE) | MIN(RiskFree Rate; g_fundamental) |  
| Fremdkapitalquote_stable | Median der Sektor-Peers: Median[ Debt / (Market Cap + Debt) ] (Branchendurchschnitt, marktwertbasiert) |  
| ROE_stable | MIN(ROE; RiskFree Rate_stable + 5%) |  
| Equity Reinvestment Rate_stable | g_stable / ROE_stable |  
| Cost of Equity_stable | RiskFree Rate + β × ERP (β = 1,0) |  
| Unternehmenstyp | IF-Klassifikation |  

Die Unternehmensklassifikation erfolgt über eine mehrstufige IF-Logik auf Basis von Umsatzwachstum, Margen, Kapitalrendite und Branchenzugehörigkeit. Dabei werden fünf Typen unterschieden: Young Growth, Growth, Mature, Declining und Financial. Zyklische Unternehmen werden im Modell bewusst nicht klassifiziert, da die zuverlässige Unterscheidung zyklischer Schwankungen von strukturellen Trends automatisiert nicht verlässlich umsetzbar ist. Diese Entscheidung wird in Kapitel 9.4 ausführlich begründet.  

#### 6.2.2.4 Collection: dcf_results  
Die Collection dcf_results enthält die finalen Ergebnisse der DCF-Bewertung. Ein zentrales Designprinzip besteht darin, dass Ergebnisse niemals überschrieben, sondern stets als neues Dokument mit einem Berechnungszeitpunkt (calculated_at) gespeichert werden. Dadurch entsteht automatisch ein historischer Verlauf aller Bewertungen, der es ermöglicht, Veränderungen im berechneten inneren Wert über die Zeit nachzuvollziehen.
Neben dem berechneten fairen Aktienpreis (intrinsic_value) und dem aktuellen Marktpreis wird ein boolesches Feld undervalued gespeichert – ein Wahrheitswert, der direkt anzeigt, ob die Aktie auf Basis der Berechnung als unterbewertet gilt (True) oder nicht (False). Darüber hinaus werden alle verwendeten Inputparameter direkt im Ergebnisdokument mitgespeichert, sodass jede historische Bewertung vollständig reproduzierbar ist.  

| Feld | Beschreibung |  
|------|-------------|  
| ticker | Börsenkürzel als Referenz |  
| company_type | Unternehmenstyp zum Berechnungszeitpunkt |  
| intrinsic_value | Berechneter fairer Aktienpreis |  
| market_price | Aktueller Marktpreis |  
| difference_absolute | Absolute Differenz in der jeweiligen Währung |   
| difference_percent | Prozentuale Abweichung vom Marktpreis |  
| undervalued | True wenn intrinsic_value > market_price |  
| Investieren | Ja/Nein |  

#### 6.2.3 Verarbeitungsprozess  
Die Verarbeitung der Daten und die Durchführung der DCF-Analyse erfolgen automatisiert in drei aufeinanderfolgenden Phasen, die durch Python-Skripte gesteuert werden. Der Gesamtprozess wird durch die Eingabe eines Ticker-Symbols ausgelöst und läuft vollständig im Hintergrund ab.  

<img width="1010" height="519" alt="image" src="https://github.com/user-attachments/assets/d3ea50d6-2d0c-4605-9730-53fbaaffaca7" />  


Phase 1 (Datenabruf)  
Im ersten Schritt werden alle benötigten Rohdaten über die FMP-API geladen. Wird ein Unternehmen dabei über seine Branchenzugehörigkeit als Financial klassifiziert, wird der Typ zwar in computed_inputs gespeichert, die nachgelagerte FCFF-Bewertung in Phase 3 jedoch übersprungen und das Dokument mit einem entsprechenden Hinweisflag versehen. Die geladenen Daten werden strukturiert in raw_data gespeichert. Sollte für eine benötigte Kennzahl kein Wert verfügbar sein, wird das Dokument mit einem entsprechenden Fehlerflag versehen und die DCF-Berechnung für dieses Unternehmen ausgesetzt.  

Phase 2 (Eigenberechnung und Klassifikation)  
Im zweiten Schritt werden alle Eigenberechnungen auf Basis der Rohdaten aus raw_data in einer fest definierten Reihenfolge durchgeführt, da einzelne Kennzahlen voneinander abhängen. Zunächst werden Invested Capital, Return on Capital und Reinvestitionsrate berechnet, da die nachhaltige Wachstumsrate g von beiden abhängt. Anschließend folgen Umsatzwachstum, Interest Coverage Ratio und synthetischer Default Spread. Abschließend wird die Unternehmensklassifikation per IF-Logik auf Basis der berechneten Kennzahlen und der Branchenzugehörigkeit durchgeführt. Alle Ergebnisse werden gemeinsam mit der aktuellen Modellversion in computed_inputs gespeichert.  

Phase 3 (DCF-Analyse)  
Für Unternehmen des Typs Financial wird Phase 3 nicht ausgeführt, da die FCFF-Logik auf sie nicht anwendbar ist (siehe Kapitel 4); für alle übrigen Typen erfolgt die Bewertung wie folgt. Im dritten Schritt erfolgt die eigentliche Unternehmensbewertung auf Basis aller Werte aus computed_inputs und raw_data. Der Free Cashflow to Firm (FCFF) wird für jeden Prognosezeitraum berechnet und diskontiert, der Terminal Value ermittelt und als Barwert addiert. Der Enterprise Value ergibt sich als Summe aller diskontierten FCFFs zuzüglich des Barwerts des Terminal Value; der Equity Value wird durch Hinzurechnung der liquiden Mittel und Abzug der Gesamtverschuldung bestimmt. Der faire Aktienpreis ergibt sich schließlich durch Division des Equity Value durch die Anzahl der ausstehenden Aktien. Das Ergebnis wird als neues Dokument mit aktuellem Zeitstempel in dcf_results gespeichert, ohne bestehende Einträge zu überschreiben. Der unmittelbare Vergleich mit dem aktuellen Marktpreis ergibt die Über- oder Unterbewertung.  

#### 6.2.4 Beispielausgabe  
Nach Abschluss aller drei Verarbeitungsphasen wird für jedes analysierte Unterneh-men eine strukturierte Ausgabe generiert, die die wesentlichen Ergebnisse der DCF-Bewertung kompakt zusammenfasst:  

| Feld | Beschreibung |  
|------|-------------|  
| Unternehmen | Name und Ticker des bewerteten Unternehmens |  
| Unternehmenstyp | Vom Modell zugeordneter Unternehmenstyp |  
| Price per Share (berechnet) | Berechneter fairer Wert je Aktie |  
| Marktpreis (aktuell) | Aktueller Marktpreis je Aktie zum Bewertungsstichtag |  
| Unterbewertet | Boolescher Wert; True, wenn Price per Share > Marktpreis |  
| Abweichung absolut | Absolute Differenz zwischen fairem Wert und Marktpreis |  
| Abweichung prozentual | Prozentuale Abweichung vom Marktpreis |  
| Investieren | Anlageempfehlung (Ja/Nein) auf Basis von undervalued |  

Das Feld undervalued bildet die zentrale Entscheidungsgröße: Es vergleicht den berechneten inneren Wert mit dem Marktpreis und steuert daraus die abschließende Anlageempfehlung im Feld Investieren. Die konkrete Ausgabe für das durchgerechnete Beispiel Apple Inc. Findet sich in Kapitel 7 (Tabelle 7.6); die Einschätzung ist dabei stets im Kontext der zugrundeliegenden Annahme zu interpretieren, insbesondere der Sensitivität gegenüber WACC und g_stable (siehe Kapitel 9.3)  

<br>  

## 7 Bewertungsmodell FCFF - Apple  
Dieses Kapitel führt die DCF-Bewertung als durchgängige Rechnung vor. Die methodischen und theoretischen Hintergründe der einzelnen Größen wurden in Kapitel 2 erläutert; hier steht die konkrete Berechnung im Vordergrund. Als durchgehendes Rechenbeispiel dient Apple Inc. (AAPL) für das Geschäftsjahr FY2024. Alle Werte sind – sofern nicht anders angegeben – in Mio. USD angegeben. Die Berechnung folgt vier Schritten: (1) Rohdaten, (2) Eigenberechnungen der Kennzahlen, (3) Projektion über zehn Jahre inklusive Terminal Value und (4) Ableitung des fairen Aktienwertes.  

### 7.1 Rohdaten (FMP, FY2024)  
Den Ausgangspunkt bilden die über die Financial Modeling Prep API (FMP) bezogenen Rohdaten des Geschäftsjahres FY2024. Für die ROC-Berechnung werden zusätzlich die Bilanzwerte des Vorjahres (FY2023) benötigt. Die folgende Tabelle fasst alle Eingabewerte zusammen.  

| Kennzahl | Wert |  
|----------|------|  
| Revenue FY2024 | 391.035 |  
| Revenue FY2023 | 383.285 |  
| EBIT / Operating Income | 123.216 |  
| Interest Expense (brutto) | 0 |  
| Income Tax Expense | 29.749 |  
| Income Before Tax | 123.485 |  
| CapEx | 9.447 |  
| D&A | 11.445 |  
| Δ Working Capital | 3.651 |  
| BV Eigenkapital FY2024 | 56.950 |  
| Total Debt FY2024 | 119.059 |  
| Cash FY2024 | 29.943 |  
| BV Eigenkapital FY2023 | 62.146 |  
| Total Debt FY2023 | 123.930 |  
| Cash FY2023 | 29.965 |  
| Market Cap (2024-09-28) | 3.456.028 |  
| Aktienkurs (2024-09-28) | 227,79 $ |  
| Diluted Shares (Mio.) | 15.242,90 |  
| Beta (levered, 5Y) | 1,093 |  
| Risikofreier Zins rf | 3,75 % |  
| Equity Risk Premium ERP | 4,53 % |  
| Long-Term Investments | 91.479 |  
| Short-Term Investment | 35.228 |  

### 7.2 Eigenberechung der Kennzahlen  
Aus den Rohdaten werden die für die Bewertung benötigten Kennzahlen berechnet. Die folgende Tabelle zeigt für jede Kennzahl die Formel und das konkrete Ergebnis für Apple. Die zugehörigen Herleitungen finden sich in den Kapiteln 2 und 3.
Apple weist in FY2024 über die FMP-API keinen separaten Bruttozinsaufwand aus (Interest Expense = 0). Da der Zinsdeckungsgrad als EBIT / Interest Expense definiert ist, würde dies zu einer Division durch null führen; das Modell fängt diesen Fall ab und ordnet das Unternehmen automatisch der höchsten Bonitätsstufe (AAA, Default Spread 0,60 %) zu. Ein Unternehmen ohne nennenswerte Zinslast weist das geringstmögliche Ausfallrisiko auf, weshalb diese Zuordnung inhaltlich korrekt ist.  

| Kennzahl | Formel | Ergebnis Apple |  
|----------|--------|---------------|  
| Steuersatz t | $$t = \frac{Tax\ Expense}{Income\ Before\ Tax}$$ | 24,09 % |  
| Invested Capital IC(t-1) | $$IC = BV\ Equity_{t-1} + Debt_{t-1} - Cash_{t-1}$$ | 156.111 |  
| After-Tax EBIT | $$EBIT_{AT} = EBIT \cdot (1 - t)$$ | 93.532 |  
| ROC | $$ROC = \frac{EBIT_{AT}}{IC_{t-1}}$$ | 59,91 % |  
| Netto-Reinvestition | $$Reinv = CapEx - D\&A + \Delta WC$$ | −5.649 |  
| Reinvestitionsrate RR | $$RR = \frac{Reinv}{EBIT_{AT}}$$ | −6,04 % |  
| FCFF (Basisjahr) | $$FCFF = EBIT_{AT} \cdot (1 - RR)$$ | 99.181 |  
| Fundamentales Wachstum g | $$g = ROC \cdot RR$$ | −3,62 % |  
| Hist. Umsatzwachstum g | $$g = \frac{Revenue_t - Revenue_{t-1}}{Revenue_{t-1}}$$ | 2,02 % |  
| Cost of Equity r_E (CAPM) | $$r_E = r_f + \beta \cdot ERP$$ | 8,70 % |  
| Zinsdeckungsgrad ICR | $$ICR = \frac{EBIT}{Interest\ Expense}$$ | n. a. (kein Zinsaufwand → AAA) |  
| Default Spread | ICR ≥ 8,5 → AAA | 0,60 % |  
| Cost of Debt r_D (nach Steuern) | $$(r_f + Spread)\cdot(1 - t)$$ | 3,30 % |  
| Eigenkapitalquote w_E | $$w_E = \frac{Market\ Cap}{Market\ Cap + Debt}$$ | 96,68 % |  
| Fremdkapitalquote w_D | $$w_D = 1 - w_E$$ | 3,32 % |  
| WACC | $$WACC = w_E r_E + w_D r_D$$ | 8,52 % |  
| g_stable | $$g_{stable} = \min(r_f, g_{fundamental})$$ | 2,02 % |  
| ROC_stable | $$ROC_{stable} = \min(ROC, WACC + 5\%)$$ | 13,52 % |  
| Reinvestment Rate_stable | $$RR_{stable} = \frac{g_{stable}}{ROC_{stable}}$$ | 14,95 % |  
| Cost of Equity (stabil) | $$r_E = r_f + \beta_{stable} \cdot ERP \ (\beta=1)$$ | 8,28 % |  
| Fremdkapitalquote_stable | Branchendurschnitt (Technology) | 7,56% |  
| WACC_stable | $$WACC_{stable} = w_E r_E + w_D r_D$$ | 7,78 % |  
| Nicht-operatives Vermögen | $$Cash + Short\ Term + Long\ Term\ Investments$$ | 156.650 |  

### 7.3 Projektion über 10 Jahre und Terminal Value  
Auf Basis der Kennzahlen werden die freien Cashflows über einen expliziten Prognosezeitraum von zehn Jahren projiziert. Wachstumsrate und Reinvestitionsrate konvergieren dabei linear auf ihre stabilen Werte. Anschließend wird der Terminal Value als ewige Rente auf den FCFF des elften Jahres berechnet. Die folgende Tabelle zeigt die zentralen Projektionsgrößen für ausgewählte Jahre (gerundet, in Mio. USD).  

| Größe | J1 | J5 | J10 | Terminal |  
|------|------|------|------|----------|  
| Revenue | 398.942 | 432.200 | 477.698 | 487.348 |  
| EBIT | 125.707 | 136.187 | 150.524 | 153.563 |  
| After-Tax EBIT | 95.423 | 103.378 | 114.261 | 116.570 |  
| Reinvestitionsrate | −3,94 % | 4,46 % | 14,95 % | 14,95 % |  
| FCFF | 99.183 | 99.183 | 98.768 | 97.169 |  
| Diskontfaktor $$ (1+WACC)^t $$ | 1,085 | 1,505 | 2,265 | — |  
| PV(FCFF) | 91.398 | 65.633 | 42.908 | — |  

Der Terminal Value ergibt sich aus dem FCFF des ersten Jahres nach dem Prognosezeitraum, diskontiert mit dem WACC der stabilen Phase abzüglich des stabilen Wachstums. Anschließend wird er auf den heutigen Zeitpunkt abgezinst:  

| Größe | Wert |  
|------|------|  
| FCFF (Jahr 11) | 99.134 |  
| WACC_stable − g_stable | $$7{,}78\% - 2{,}02\% = 5{,}87\%$$ |  
| Terminal Value | 1.688.695 |  
| PV(Terminal Value) | 745.698 |  
| TV-Anteil am Enterprise Value | 53,60 % |  

### 7.4 Ableitung des fairen Aktienwertes  
Die Summe der diskontierten FCFFs zuzüglich des Barwerts des Terminal Value ergibt den Enterprise Value. Durch Addition der nicht-operativen Vermögenswerte und Abzug der Schulden folgt der Equity Value, geteilt durch die Anzahl der Aktien der faire Wert je Aktie.  

| Schritt | Berechnung | Wert |  
|--------|------------|------|  
| Summe PV(FCFF) J1–J10 | Σ diskontierte FCFFs | 646.516 |  
| + PV(Terminal Value) | $$TV / (1+WACC)^{10}$$ | 745.698 |  
| = Enterprise Value | Σ PV(FCFF) + PV(TV) | 1.392.214 |  
| + Nicht-op. Vermögen | Cash + ST + LT Investments | 156.650 |  
| − Total Debt |  | 119.059 |  
| = Equity Value | EV + Nicht-op. Vermögen − Debt | 1.429.805 |  
| ÷ Diluted Shares (Mio.) |  | 15.242,90 |  
| = Fairer Wert je Aktie | Equity Value / Aktienzahl | 93,80 $ |  

### 7.5 Ausgabe  
| Unternehmen | Apple Inc. (AAPL) |  
|------------|-------------------|  
| Unternehmenstyp | Mature Company |  
| Price per Share (berechnet) | 93,80 $ (2024) |  
| Marktpreis (aktuell) | 227,79 $ (2024) |  
| Unterbewertet | False |  
| Abweichung absolut | -133,99 $ |  
| Abweichung prozentual | -58,82 % |  
| Investieren | Nein – deutlich überbewertet |  

Um das Apple-Ergebnis einzuordnen, wird QUALCOMM Incorporated (QCOM) als kontrastierender Vergleichsfall herangezogen. QUALCOMM eignet sich als Vergleich besonders, weil es vom Modell ebenfalls als Mature Company klassifiziert wird und aus demselben Sektor stammt, divergierende Ergebnisse lassen sich somit nicht auf unterschiedliche Modellannahmen, sondern allein auf die unterschiedliche Diskrepanz zwischen historisch abgeleitetem und marktimpliziertem Wachstum zurückführen. Die folgende Tabelle stellt das Bewertungsergebnis dem von Apple gegenüber.  

| Unternehmen | QUALCOMM Incorporated (QCOM) |  
|------------|-------------------------------|  
| Unternehmenstyp | Mature Company |  
| Price per Share (berechnet) | 194,98 $ (2024) |  
| Marktpreis (aktuell) | 192,70 $ (2024) |  
| Unterbewertet | True |  
| Abweichung absolut | +22,65 $ |  
| Abweichung prozentual | +13,32 % |  
| Investieren | Kaufen – unterbewertet |  

Der direkte Vergleich beider Bewertungsergebnisse liefert eine eindeutige Aussage: Während Apple mit einer Abweichung von −58,82% überbewertet erscheint und das Modell klar von einer Investition abrät, signalisiert das Modell für QUALCOMM Incorporated (QCOM) eine Unterbewertung von +13,32% gegenüber dem aktuellen Marktpreis von 170,05$. Der berechnete innere Wert von 192,70$ liegt damit um 22,65$ über dem Marktpreis, eine Sicherheitsmarge, die aus einer wertorientierten Perspektive nach Damodaran klar für QUALCOMM als attraktiveres Investment spricht.
Der Vergleich beider Bewertungsergebnisse offenbart eine strukturell interessante Asymmetrie, die über die bloße Feststellung „Apple überbewertet, QUALCOMM unterbewertet" hinausgeht. Beide Unternehmen werden vom Modell als Mature Company klassifiziert und mit identischer Bewertungslogik behandelt, dennoch divergieren die Ergebnisse um über 73 Prozentpunkte. Der entscheidende Treiber liegt nicht im WACC (Apple: 8,52%, QUALCOMM: 8,86%), sondern in der Diskrepanz zwischen modelliertem und marktimpliziertem Wachstum. Apples Marktpreis von 227,79$ impliziert, dass der Markt ein anhaltend hohes Services-Wachstum von über 10% jährlich einpreist, eine Annahme, die das regelbasierte Modell auf Basis historischer FCFFs nicht stützen kann. QUALCOMMs Marktpreis von 170,05$ hingegen spiegelt die strukturellen Wachstumstreiber, 5G-Infrastrukturausbau, KI-fähige Mobilchips, Diversifizierung in Automotive offenbar noch nicht vollständig wider, weshalb das Modell mit 192,70$ (2024) eine Sicherheitsmarge von über 15% ausweist. Dieser Befund ist methodisch konsistent: Ein DCF-Modell, das Wachstum konservativ aus historischen Daten ableitet, wird Unternehmen mit hohen Markterwartungen systematisch als überbewertet einstufen und Unternehmen, deren Zukunftspotenzial der Markt noch nicht vollständig einpreist, als unterbewertet. Apple und QUALCOMM illustrieren genau diese zwei Seiten desselben Mechanismus.  

<br>  

## 8 Bewertungsmodell FCFE - JPMorgan Chase & Co.  
Zur Validierung des FCFE-Pfads wird die Bewertung am Beispiel von JPMorgan Chase & Co. (JPM) für das Geschäftsjahr FY2024 vollständig durchgerechnet. JPMorgan eignet sich als Beispiel, weil das Modell das Unternehmen über seine Branchenzugehörigkeit (Sector = Financial) automatisch dem FCFE-Pfad zuordnet und damit – anders als beim FCFF-basierten Apple-Beispiel in Kapitel 7 – die zweite Bewertungslogik des Modells exemplarisch zeigt. Alle Rohdaten stammen aus der Financial Modeling Prep API (FY2024, Summe der vier Quartale bzw. Bilanzstichtag 31.12.2024); Werte in Mio. USD, sofern nicht anders angegeben.  

| Kennzahl | Wert |  
|----------|------|  
| Net Income FY2024 | 58.471 |  
| Net Income FY2023 | 49.552 |  
| Total Stockholders Equity FY2024 | 344.758 |  
| Total Stockholders Equity FY2023 | 327.878 |  
| Dividends Paid (Betrag) | 14.783 |  
| Beta (levered) | 1,066 |  
| Risikofreier Zins (r_f) (31.12.2024) | 4,57 % |  
| Equity Risk Premium (ERP) | 4,53 % |  
| Diluted Shares (Mio.) | 2.842,40 |  
| Aktienkurs (31.12.2024) | 239,71 $ |  

Der risikofreie Zins wird hier – abweichend vom Apple-Beispiel (RiskFree Rate = 3,75 %, Stichtag September 2024) – mit 4,57 % angesetzt, da er stets auf den Bewertungsstichtag des jeweiligen Unternehmens zu beziehen ist; die 10-jährige US-Treasury rentierte zum Bilanzstichtag JPMorgans (31.12.2024) bei rund 4,6 %.

| Kennzahl | Formel | Ergebnis |  
|----------|--------|----------|  
| Return on Equity (ROE) | $$ROE = \frac{Net\ Income_t}{BV\ Equity_{t-1}}$$ | 17,83 % |  
| Equity Reinvestment | $$BV\ Equity_t - BV\ Equity_{t-1}$$ | 16.880 |  
| Equity Reinvestment Rate | $$\frac{Equity\ Reinvestment}{Net\ Income_t}$$ | 28,87 % |  
| FCFE (Basisjahr) | $$Net\ Income_t - Equity\ Reinvestment$$ | 41.591 |  
| Fundamentales Wachstum g | $$g = RR \cdot ROE$$ | 5,15 % |   
| Payout Ratio | $$\frac{Dividends}{Net\ Income_t}$$ | 25,28 % |  
| Cost of Equity r_E | $$r_E = r_f + \beta \cdot ERP$$ | 9,40 % |  
| g_stable | $$g_{stable} = \min(r_f, g_{fundamental})$$ | 4,57 % |  
| Cost of Equity_stable | $$r_E = r_f + \beta_{stable} \cdot ERP$$ | 9,10 % |  
| ROE_stable | $$ROE = \min(ROE_{hist}, r_E + 5\%)$$ | 14,10 % |  
| Equity Reinvestment Rate_stable | $$RR_{stable} = \frac{g_{stable}}{ROE_{stable}}$$ | 32,41 % |  

Anders als im Apple-Beispiel ist das fundamentale Wachstum hier mit 5,15 % positiv, sodass die in Kapitel 3 beschriebene Fallback-Regel auf das historische Wachstum nicht greift. Da das fundamentale g (5,15 %) jedoch den risikofreien Zins (4,57 %) übersteigt, wird g_stable durch die Deckelung auf 4,57 % begrenzt – ein anschauliches Beispiel dafür, dass die Obergrenze tatsächlich bindet.  

| Größe | J1 | J5 | J10 | Terminal |  
|------|------|------|------|----------|  
| Net Income | 61.447 | 74.536 | 93.713 | 97.996 |  
| Equity Reinvestment Rate | 29,22 % | 30,64 % | 32,41 % | 32,41 % |  
| FCFE | 43.490 | 51.698 | 63.339 | 66.234 |  
| Diskontfaktor (1 + r_E)^t | 1,094 | 1,567 | 2,457 | — |  
| PV(FCFE) | 39.974 | 32.992 | 25.795 | — |  

| Schritt | Wert |  
|--------|------|  
| Summe PV(FCFE) J1–J10 | 324.407 |  
| + PV (Terminal Value) | 595.456 |  
| = Equity Value | 919.863 |  
| ÷ Diluted Shares (Mio.) | 2.842,40 |  
| = Fairer Wert je Aktie | 323,62 $ |  
| Aktueller Marktpreis | 239,71 $ |  
| Abweichung prozentual | +35,01 % |  
| Abweichung absolut | +83,91 $ |  

Der berechnete faire Wert von 323,62 $ liegt rund 35 % über dem Marktpreis von 239,71 $; das Modell stuft JPMorgan damit als unterbewertet ein. Der Terminal Value trägt 64,7 % zum Equity Value bei – ein im Vergleich zum Apple-Beispiel (69,4 %) etwas geringerer, aber weiterhin dominierender Anteil, was die in Kapitel 9.3 diskutierte Sensitivität auch für den FCFE-Pfad bestätigt. Methodische Einordnung: Das Beispiel zeigt zugleich eine bewusste Grenze des vereinfachten FCFE-Pfads. Die Equity Reinvestment wird im Modell als Veränderung des bilanziellen Eigenkapitals (BV Equity_t − BV Equity_(t-1)) approximiert. Bei JPMorgan unterschätzt dieser Ansatz die tatsächliche Kapitalrückführung an die Aktionäre, da ein erheblicher Teil des Gewinns nicht über Dividenden, sondern über Aktienrückkäufe ausgeschüttet wird, die den Eigenkapital-Buchwert mindern und damit rechnerisch als geringere Reinvestition erscheinen. Damodaran empfiehlt für Banken aus diesem Grund präzisere, eigenkapitalorientierte Verfahren (etwa ein Excess-Return- oder Dividendenmodell auf Basis regulatorischer Kapitalkennzahlen). Da die hierfür nötigen Größen über die FMP-API nur eingeschränkt verfügbar sind, verwendet das Modell bewusst die vereinfachte FCFE-Formel; die Verfeinerung ist Teil des nachfolgenden Praxisprojekts (vgl. Kapitel 9.4).  

<br>  

## 9 Grenzen der DCF-Bewertung  
Das in den Kapiteln 5 und 6 entwickelte Modell ermöglicht eine systematische und automatisierte DCF-Bewertung. Jedes Modell hat jedoch Grenzen, und gerade bei einem automatisierten System ist es wichtig, diese transparent zu machen. Kapitel 9 reflektiert daher kritisch, wo das Modell an methodische und datenseitige Grenzen stößt.

### 9.1	Das Terminal Value Problem  
Der Terminal Value stellt in nahezu jedem DCF-Modell den größten Einzelposten dar. Insbesondere bei Wachstumsunternehmen kann er 70 bis 80 Prozent des gesamten Unternehmenswertes ausmachen. Damit hängt das Bewertungsergebnis maßgeblich von zwei Parametern ab: der stabilen Wachstumsrate g_stable und dem Diskontsatz der Terminalphase (WACC im FCFF-Pfad bzw. Cost of Equity im FCFE-Pfad).
Im entwickelten Modell wird g_stable bewusst durch den risikofreien Zinssatz gedeckelt, um unrealistische Wachstumsannahmen zu vermeiden. Diese Deckelung ist methodisch begründet, da Unternehmen langfristig nicht dauerhaft schneller wachsen können als die Gesamtwirtschaft. Dennoch bedeutet bereits eine Abweichung von einem halben Prozentpunkt bei g_stable oder WACC eine erhebliche Verschiebung des berechneten Aktienwertes. Das Modell gibt diesen Wert als einzelne Zahl aus, ohne die zugrundeliegende Sensitivität sichtbar zu machen, eine Limitation, die bei der Interpretation der Ergebnisse stets berücksichtigt werden sollte.
Um diese Sensitivität zu veranschaulichen, wurde der faire Wert je Aktie am Beispiel von Apple (FY2024) für verschiedene Kombinationen von WACC und g_stable berechnet. Dabei wurden beide Parameter systematisch variiert, während alle übrigen Modellannahmen konstant gehalten wurden. Der Basisfall ergibt bei WACC = 8,52 % und g_stable = 2,02 % einen fairen Wert von 94,71$ je Aktie.  

## [Tabelle]

Die Farbgebung verdeutlicht die Bandbreite der möglichen Ergebnisse. Grün markierte Felder kennzeichnen Szenarien, in denen der faire Wert den Basisfall deutlich übersteigt, im optimistischsten Szenario (WACC = 7,52 %, g_stable = 3,02 %) erreicht der faire Wert 165,66 $, was die Hebelwirkung kleiner Parameteränderungen im Bereich des Terminal Value illustriert. Blau hervorgehoben ist der Basisfall selbst. Gelb hinterlegte Felder bewegen sich in einem moderaten Bereich zwischen 132 $ und 158 $ und damit nahe am Basisfall. Rot markierte Felder kennzeichnen Szenarien mit einem fairen Wert unter 130 $, in denen das Modell Apple als noch stärker überbewertet einstufen würde.
Die Tabelle zeigt: Eine WACC-Erhöhung um lediglich einen Prozentpunkt von 8,52 % auf 9,52 %, reduziert den fairen Wert von 94,71$ auf 132,16 $, ein Rückgang von rund 6,4 %. Eine entsprechende WACC-Senkung auf 7,52 % erhöht den Wert hingegen auf 150,68 $ (+6,7 %). Eine Variation der stabilen Wachstumsrate von 2,02 % auf 3,02 % steigert den fairen Wert auf 156,14 $ (+10,6 %); eine Senkung auf 1,02 % reduziert ihn auf 130,19 $ (–7,8 %). Diese Asymmetrie ist charakteristisch für die Gordon-Growth-Formel des Terminal Value: Je näher WACC und g_stable beieinander liegen, desto stärker reagiert der Nenner auf marginale Änderungen, weshalb Veränderungen von g_stable das Ergebnis tendenziell stärker beeinflussen als WACC-Variationen gleicher Größenordnung.
Entscheidend ist jedoch die übergeordnete Aussage: Selbst im optimistischsten Szenario (165,66 $) bleibt der faire Wert deutlich unter dem aktuellen Marktpreis von 227,79 $. Apple wird damit in allen plausiblen Parameterkombinationen als überbewertet eingestuft – die Bewertung ist robust gegenüber Annahmen Variationen im Terminal Value. Die tatsächliche Bandbreite plausibler Ergebnisse reicht von 121 $ bis 166 $ und bestätigt die Überbewertung über das gesamte Spektrum.
Die WACC/g_stable-Matrix zeigt die Modellsensitivität unter konstanten Ertragsannahmen. Für Apple ist jedoch ein weiterer Parameter besonders relevant: die EBIT-Marge. Apples aktuell hohe Marge von 31,5 % (FY2024) ist zu einem erheblichen Teil durch das margenstarke Services-Segment getrieben (Bruttomarge Services: ~74 %). Sollte der regulatorische Druck auf den App Store etwa durch den Digital Markets Act der EU oder laufende Kartellverfahren in den USA zu einer erzwungenen Öffnung des Ökosystems führen, ist ein Margenrückgang von 2–3 Prozentpunkten ein realistisches Szenario. Eine Reduktion der EBIT-Marge von 31,5 % auf 29,5 % reduziert den FCFF im Basisjahr von 93,7 Mrd. USD auf rechnerisch rund 87,6 Mrd. USD, was bei sonst unveränderten Annahmen den fairen Wert je Aktie von 94,71$ auf ca. 132 $ drückt. Apple bleibt damit in allen Szenarien deutlich überbewertet, aber der Befund verdeutlicht: Die größte Einzelrisikoquelle für das Modell ist nicht der WACC, sondern die Nachhaltigkeit der Services-Marge, ein Faktor, den reine Parametermatrizen nicht abbilden.  

### 9.2	Garbage in, Garbage out – die Qualität der FMP-Daten  
Das Modell bezieht sämtliche Eingabedaten ausschließlich über die Financial Modeling Prep API. Diese Abhängigkeit von einer einzigen Datenquelle birgt ein grundlegendes Risiko: Fehlerhafte, unvollständige oder falsch gemeldete Daten fließen direkt in die Bewertung ein, ohne dass eine manuelle Plausibilitätsprüfung stattfindet.
Besonders kritisch ist dies bei kleineren oder internationalen Unternehmen, bei denen FMP vereinzelt Datenlücken aufweist oder Kennzahlen wie CapEx und Working Capital inkonsistent ausgewiesen werden. Auch Unterschiede in Rechnungslegungsstandards, etwa zwischen US-GAAP und IFRS – können dazu führen, dass vergleichbare Kennzahlen unterschiedlich strukturiert sind und die Berechnungslogik des Modells zu ver-zerrten Ergebnissen führt.
Liegt für eine benötigte Kennzahl kein Wert vor, wird die DCF-Berechnung für das be-treffende Unternehmen ausgesetzt. Eine darüberhinausgehende Qualitätsprüfung der gelieferten Rohdaten findet im aktuellen Modell nicht statt und stellt daher eine bewuss-te Limitation dar.

### 9.3	Historische Daten als Zukunftsprognose  
Das Modell leitet zentrale Werttreiber wie Umsatzwachstum, ROC und Reinvestitionsrate aus historischen Finanzdaten ab. Diese Vorgehensweise ist methodisch nachvollziehbar, da historische Kennzahlen als Ankerpunkt für zukünftige Entwicklungen dienen. Gleichzeitig birgt sie eine strukturelle Schwäche: Einmaleffekte, Sonderabschreibungen, Akquisitionen oder außerordentliche Erträge verzerren die historischen Werte und fließen ungefiltert in die Prognose ein (vgl. Penman, 2013, S. 412 ff.).
Ein Unternehmen das im letzten Geschäftsjahr eine große Akquisition durchgeführt hat, weist möglicherweise einen stark erhöhten Reinvestitionsbedarf aus, der nicht die nachhaltige operative Reinvestitionsrate widerspiegelt. Das Modell erkennt solche Einmaleffekte nicht und übernimmt die historischen Werte unbereinigt. Dies kann zu Über- oder Unterschätzungen der zukünftigen Cashflows führen, insbesondere bei Unternehmen in Übergangsphasen ihres Lebenszyklus.
Damodaran selbst betont, dass eine Bewertung stets auf einer konsistenten Investment Story basieren muss, also einer qualitativen Einschätzung der Unternehmensentwicklung, die die Zahlen ergänzt und einordnet. Ein vollständig automatisiertes Modell kann diese narrative Komponente per Definition nicht leisten (vgl. Damodaran, Narrative and Numbers, 2017, S. 35 ff.)  

### 9.4	Wo das Modell bewusst an Grenzen stößt  
Neben den beschriebenen methodischen Grenzen gibt es eine Reihe bewusster Vereinfachungen im Modell, die im Interesse der Automatisierbarkeit getroffen wurden und transparent gemacht werden sollten.
Der Unternehmenstyp Cyclical nach Damodaran wird im Modell bewusst nicht umgesetzt. Damodaran empfiehlt für zyklische Unternehmen die Verwendung normalisierter Earnings, die den Gewinn über einen vollständigen Konjunkturzyklus mitteln, statt den aktuellen Jahreswert als Ausgangspunkt der Projektion zu verwenden (vgl. Damodaran, Investment Valuation, 2025, Kap. 18). Konkret bedeutet das: Für einen Stahlhersteller wie Nucor oder einen Halbleiterzulieferer wie Lam Research müsste das EBIT über 7–10 Jahre gemittelt werden, um den strukturellen Ertrag von zyklischen Ausschlägen zu trennen. Diese Normalisierung setzt zweierlei voraus: erstens eine Zyklusdefinition je Branche, also die Festlegung, wann ein Zyklus beginnt und endet und zweitens eine Branchendatenbank, die Unternehmen einem Zyklus zuordnet. Beides ist manuell möglich, aber automatisiert nicht zuverlässig umsetzbar, da FMP keine Zyklusmarkierungen liefert und eine rein kennzahlenbasierte Zykluserkennung (etwa über Umsatzschwankungen) strukturelle Trends nicht von konjunkturellen Schwankungen trennen kann. Das Modell schließt zyklische Unternehmen daher bewusst aus, nicht weil die Methode versagt, sondern weil eine automatisierte Normalisierung ohne Branchenkontext zu systematisch verzerrten Bewertungsergebnissen führen würde, die methodisch schwerer wiegen als der Ausschluss selbst. Die zuverlässige Erkennung zyklischer Unternehmen würde erfordern, konjunkturbedingte Schwankungen in den Kennzahlen von strukturellen Trends zu unterscheiden, eine Anforderung, die sich automatisiert nicht zuverlässig erfüllen lässt. 
In der Bewertungspraxis beschreibt Damodaran in Kapitel 10 „The Little Book of Valuation“ drei Standardtechniken zur Normalisierung von Gewinnen und Cashflows zyklischer Unternehmen: erstens den absoluten Durchschnitt über die Zeit, bei dem Ergebnisse über einen vollständigen Konjunkturzyklus von typischerweise fünf bis zehn Jahren gemittelt werden; zweitens den relativen Durchschnitt über die Zeit, bei dem etwa die operative Marge statt des absoluten Gewinns gemittelt wird; sowie drittens Branchendurchschnitte, die bei Unternehmen mit kurzer oder unzuverlässiger Historie herangezogen werden. Da alle drei Ansätze eine manuelle Einschätzung erfordern, welche Jahre als repräsentativ für den Zyklus gelten, ist eine zuverlässige Automatisierung im vorliegenden Modell nicht umsetzbar (vgl. Damodaran, The Little Book of Valuation, 2024, Kap. 10).
Über die Cyclical-Ausnahme hinaus stößt auch die Klassifikationslogik selbst an methodische Grenzen, die Damodaran explizit thematisiert. Die Wahl des Schwellenwerts bezeichnet er als subjektive Entscheidung – ein Unternehmen mit 9,8 % Umsatzwachstum wird als Mature klassifiziert, ein anderes mit 10,2 % als Growth, obwohl der wirtschaftliche Unterschied marginal ist. Damodaran vergleicht die Klassifikation zudem mit dem Versuch, anhand eines Teenagers vorherzusagen, wie dieser im mittleren Alter aussehen wird – eine inhärent unsichere Übung. Während ein menschlicher Analyst die Modellannahmen am Übergang zwischen zwei Phasen schrittweise mischen kann, zwingt das automatisierte Modell eine eindeutige Zuordnung. Diese Grenzfälle sind keine Implementierungsfehler, sondern systemimmanent bei jeder regelbasierten Klassifikation und werden von Damodaran selbst als methodische Schwäche anerkannt.
Der Equity Risk Premium wird in der aktuellen Modellversion einheitlich mit dem US-amerikanischen Implied ERP angesetzt. Da das Modell grundsätzlich Unternehmen jeder Herkunft bewerten kann, ist diese Vereinfachung bei internationalen Unternehmen methodisch ungenau. Als Weiterentwicklung ist geplant, die Länderkennung des Unternehmens automatisch über die FMP-API zu beziehen und auf Basis einer IF-Logik den entsprechenden länderspezifischen ERP aus der Damodaran Country Risk Premium Tabelle zuzuweisen, analog zur bereits implementierten Unternehmensklassifikation in Kapitel 4.
Eng damit verbunden ist der Fall, dass ein Unternehmen nicht nur zwischen zwei Phasen liegt, sondern gleichzeitig Merkmale mehrerer Typen aufweist – etwa ein insgesamt reifes Unternehmen mit einem einzelnen, schnell wachsenden Geschäftssegment. Da das Modell jedem Unternehmen genau einen Typ zuweist, wird in solchen Fällen das dominierende Merkmal gewählt, also die Phase, die den größten Teil von Umsatz und Cashflow bestimmt; abweichende Segmente werden dabei nicht gesondert erfasst. Die lineare Konvergenz von Wachstum und Reinvestitionsrate über den Prognosezeitraum mildert dies, indem sie einen gleitenden Übergang in die stabile Phase abbildet, statt eine starre Momentaufnahme zu unterstellen. Eine vollständig saubere Lösung wäre eine getrennte Bewertung der einzelnen Segmente (Sum-of-the-Parts) mit jeweils pha-sengerechten Annahmen; dieser Ansatz ist jedoch deutlich aufwendiger und lässt sich nicht zuverlässig automatisieren, weshalb er im vorliegenden Modell bewusst nicht um-gesetzt wird. In der Bewertungstheorie wird ein solcher Fall grundsätzlich auf zwei Wegen behandelt. Zum einen über das dominierende Merkmal: Das Unternehmen wird derjenigen Phase zugeordnet, die den größten Teil von Umsatz und Cashflow be-stimmt, sodass untergeordnete Segmente vereinfachend mit den Annahmen der Hauptphase bewertet werden. Zum anderen über eine segmentweise Bewertung (Sum-of-the-Parts), bei der jedes Segment entsprechend seiner eigenen Lebenszyklusphase mit eigenen Annahmen bewertet und die Teilwerte anschließend zum Gesamtwert addiert werden. Während der erste Weg einfacher und automatisierbar ist, gilt der zweite als methodisch genauer, setzt jedoch die Verfügbarkeit hinreichend detaillierter Segmentdaten voraus.  

<br>  

## 10	Fazit  
Die vorangegangenen Kapitel haben gezeigt, wie ein vollständiges konzeptionelles Fundament für eine automatisierte DCF-Bewertung nach Damodaran aufgebaut werden kann, von der theoretischen Grundlage über die Klassifikationslogik und Datenbankarchitektur bis hin zu den methodischen Grenzen. Kapitel 9 fasst die zentralen Ergebnisse zusammen und zeigt auf, was im nachfolgenden Praxisprojekt konkret umgesetzt wird.  

### 10.1	Zentrale Ergebnisse  
Ziel dieser Arbeit war die Entwicklung eines konzeptionellen Fundaments für eine automatisierte Unternehmensbewertung auf Basis der DCF-Methode nach Aswath Damodaran. Dieses Fundament wurde in drei aufeinander aufbauenden Schritten erarbeitet.
Zunächst wurde die theoretische Grundlage der DCF-Methode systematisch aufgearbeitet. Die zentralen Werttreiber Wachstum, Profitabilität, Reinvestition und Risiko wurden hergeleitet und in ihrer Wechselwirkung beschrieben. Die vollständige Bewertungslogik von FCFF über Enterprise Value und Equity Value bis zum theoretischen Aktienkurs wurde dabei so aufgebaut, dass sie direkt in ein automatisiertes System überführt werden kann.
Im zweiten Schritt wurde eine Klassifikationslogik entwickelt, die Unternehmen anhand messbarer Finanzkennzahlen automatisch einem Unternehmenstyp nach Damodaran zuordnet. Diese Einordnung bildet die Grundlage für die differenzierte Ableitung von Modellannahmen.
Im dritten Schritt wurde eine vollständige Datenbankarchitektur auf Basis von MongoDB konzipiert, die Rohdaten, berechnete Kennzahlen und Bewertungsergebnisse strukturiert trennt. Der dreiphasige Verarbeitungsprozess, Datenabruf, Eigenberechnung und DCF-Analyse, wurde so ausgelegt, dass er im Praxisprojekt direkt implementiert werden kann.   

### 10.2	Ausblick  
Die vorliegende Arbeit ordnet sich in eine dreistufige Bearbeitung ein. Das aktuelle WI-Projekt legt das konzeptionelle Fundament für ein automatisiertes DCF-Bewertungssystem: die theoretische Grundlage, die Klassifikationslogik, die Datenbankarchitektur und die methodischen Grenzen. Im darauf aufbauenden Praxisprojekt erfolgt die eigentliche technische Umsetzung, also die Implementierung der Python-Skripte, die Anbindung der MongoDB-Datenbank und die Programmierung der automatisierten Bewertungslogik. In der abschließenden Bachelorarbeit wird das so entstandene Modell schließlich evaluiert: Anhand einer breiteren Stichprobe von Unternehmen wird untersucht, ob die automatisierten Bewertungsergebnisse plausibel und belastbar sind und inwieweit das Modell über die in dieser Arbeit betrachteten Einzelbeispiele hinaus zuverlässig funktioniert.  

<br>

## Autor
**Philipp Eichner** – Student Wirtschaftsinformatik

