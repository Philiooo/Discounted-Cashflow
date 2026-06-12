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

<br>  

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

<br>  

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

Multiples spiegeln stets nur wider, wie der Markt vergleichbare Unternehmen gerade bewertet – nicht, was ein Unternehmen tatsächlich wert ist. Sind alle Vergleichsunter-nehmen überbewertet, erscheint auch das analysierte Unternehmen zu Recht bewertet. Die DCF-Methode umgeht dieses Problem, indem sie den Wert ausschließlich aus den eigenen zukünftigen Cashflows ableitet. Damodaran weist dabei darauf hin, dass jede Bewertung durch subjektive Annahmen geprägt ist („All valuations are biased“) und empfiehlt, eigene Annahmen vor der Analyse bewusst zu reflektieren (vgl. Damodaran, The Little Book of Valuation, 2024).  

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
Die Bewertung folgt einer festen Kette: Die Summe der diskontierten freien Cashflows ergibt zusammen mit dem Barwert des Terminal Value den Enterprise Value – den Gesamtwert des operativen Geschäfts. Durch Addition der nicht-operativen Vermögenswerte (etwa Cash und Wertpapiere) und Abzug der Schulden ergibt sich der Equity Value, also der Wert, der den Aktionären zusteht. Geteilt durch die Anzahl der ausge-gebenen Aktien folgt daraus der theoretische faire Aktienkurs.
Da ein Unternehmen nicht nur über einen begrenzten Prognosezeitraum, sondern grundsätzlich unbegrenzt fortbesteht, wird der Wert nach dem expliziten Prognosehori-zont im Terminal Value zusammengefasst. Dieser bildet in der Praxis häufig den größ-ten Anteil am Gesamtwert. Konzeptionell gilt dabei eine wichtige Grenze: Kein Unternehmen kann auf Dauer schneller wachsen als die gesamte Volkswirtschaft. Die unterstellte ewige Wachstumsrate muss daher realistisch gedeckelt werden. Die genaue Berechnung des Terminal Value wird in Kapitel 5 gezeigt; seine besondere Sensitivität gegenüber den Annahmen wird in Kapitel 9 kritisch diskutiert.  

### 2.9	Abgrenzung FCFF und FCFE  
In der DCF-Bewertung existieren zwei grundlegende Varianten, die sich in der Wahl der Cashflow-Größe und des zugehörigen Diskontierungssatzes unterscheiden: der Free Cashflow to Firm (FCFF) und der Free Cashflow to Equity (FCFE).
Der FCFF bezeichnet den Zahlungsmittelüberschuss, der einem Unternehmen nach Steuern und nach allen Reinvestitionen verbleibt – jedoch vor Zins- und Tilgungszahlungen an Fremdkapitalgeber. Er steht somit der Gesamtheit aller Kapitalgeber zur Verfügung. Diskontiert wird der FCFF mit den gewichteten Kapitalkosten (WACC), die das Risiko beider Kapitalgebergruppen widerspiegeln. Das Ergebnis ist der Enterprise Va-lue.
Der FCFE hingegen bezeichnet den Cashflow, der nach Abzug von Zinsen, Tilgungen und Reinvestitionen ausschließlich den Eigenkapitalgebern zufließt. Er wird mit den Eigenkapitalkosten (Cost of Equity) diskontiert und liefert direkt den Equity Value. Beide Ansätze sind bei konsistenter Anwendung äquivalent und führen bei identischen An-nahmen zum gleichen Ergebnis.  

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
Revenue (Umsatz) bezeichnet die Bruttoeinnahmen aus dem Verkauf von Produkten oder Dienstleistungen, die nach dem Prinzip der periodengerechten Abgrenzung zum Zeitpunkt des Verkaufs und nicht erst bei tatsächlichem Zahlungseingang erfasst werden. Er bildet für Damodaran das fundamentale Fundament jeder Bewertung, da alle Prognosen für zukünftige Gewinne und Cashflows zwingend mit der Schätzung der Erlöse beginnen müssen.  

### 2 Expected Revenue Growth  
Expected Revenue Growth beschreibt das erwartete zukünftige Umsatzwachstum eines Unternehmens. Die Kennzahl zeigt, wie stark die Umsätze in den kommenden Jahren voraussichtlich steigen werden. Sie bildet die Grundlage jeder Unternehmensbewertung, da durch die Schätzung des Marktpotenzials sowie des angestrebten Marktanteils die Basis für zukünftige Cashflow-Prognosen geschaffen wird.  

### 3 Return on Invested Capital  
Der Return on Capital (ROC) oder auch Return on Invested Capital (ROIC) misst die Rentabilität des eingesetzten Kapitals und zeigt, wie effizient ein Unternehmen Eigen- und Fremdkapital nutzt, um operative Gewinne zu erzielen. 

$$ ROC=  (EBIT ×(1-Steuersatz))/(Investiertes Kapital) $$  

Der ROC spielt eine wichtige Rolle bei der Unternehmensbewertung, da er gemeinsam mit der Reinvestitionsrate das zukünftige Wachstum eines Unternehmens beeinflusst. Ein Unternehmen schafft dabei nur dann zusätzlichen Wert, wenn der ROC über den Kapitalkosten (WACC) liegt (vgl. Damodaran, The Little Book of Valuation, 2024; Koller et al., 2020, S. 212 ff.).  

### 4 Operating Income (EBIT)  
Das Operating Income bzw. EBIT (Earnings Before Interest and Taxes) bezeichnet den operativen Gewinn eines Unternehmens vor Zinsen und Steuern. Es wird durch den Abzug der operativen Aufwendungen, wie Material- und Personalkosten, vom Umsatz berechnet und zeigt die Profitabilität der gewöhnlichen Geschäftstätigkeit. Das Operating Income stellt eine zentrale Kennzahl in der Unternehmensbewertung dar, da es die Grundlage für die Berechnung des Free Cashflow to the Firm (FCFF) sowie den Return on Invested Capital (ROC) bildet. Zusätzlich dient es zur Ermittlung wichtiger Kennzahlen wie der operativen Marge und des Zinsdeckungsgrads. Bei Unternehmen mit stark schwankenden Ergebnissen oder hohen Forschungs- und Entwicklungsausgaben kann das EBIT zudem bereinigt oder normalisiert werden, um die tatsächliche operative Leistungsfähigkeit besser darzustellen.  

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

<br>  

## 4 Unternehmenstypen nach Damodaran  
Die in Kapitel 2 erarbeiteten Werttreiber, Wachstum, Profitabilität, Reinvestition und Risiko, entwickeln sich je nach Unternehmensphase grundlegend unterschiedlich. Damodaran unterscheidet Unternehmen anhand ihres Entwicklungsstadiums im Lebenszyklus, von jungen Wachstumsunternehmen mit negativen Cashflows bis hin zu schrumpfenden Unternehmen, bei denen der Restwert dominiert. Diese Einordnung ist kein rein theoretisches Konstrukt, sondern hat direkte Auswirkungen auf die Modellierung: Je nach Unternehmenstyp verschieben sich Wachstumsannahmen, Margenentwicklung und Reinvestitionsbedarf erheblich.
Neben den vier lebenszyklusbasierten Typen beschreibt Damodaran auch Cyclical Companies, Unternehmen, deren Ergebnisse stark mit dem Konjunkturzyklus schwan-ken, wie etwa Automobil- oder Stahlhersteller. Da die zuverlässige Erkennung dieses Typs voraussetzt, dass zyklische Schwankungen von strukturellen Trends unterschieden werden können, wird er im Modell nicht umgesetzt (siehe Kapitel 9.4).
Die nachfolgende Tabelle gibt einen Überblick über alle sechs Unternehmenstypen. Die Spalte „Bedingung" beschreibt die IF-Logik, anhand derer ein Unternehmen im Modell automatisch einem Typ zugeordnet wird.  

| Typ | Merkmale | Bewertungsfokus | Beispiel |  
|-----|----------|-----------------|----------|  
| Young Growth | Sehr hohes Umsatzwachstum, negatives EBIT, hohe Reinvestitionen, hohe Unsicherheit | Zukünftige Cashflows, Skalierbarkeit, Terminal Value, Failure Risk | Rivian Automotive |  
| Growth | Starkes Wachstum, steigende Margen, erste Profitabilität, hohe Reinvestitionen | Wachstumspotenzial, zukünftige Margen, nachhaltige Cashflows | NVIDIA |  
| Mature | Stabile Umsätze, hohe Margen, positive Cashflows, geringes Risiko | Nachhaltige Cashflows, Kapitalallokation, DCF | Apple |  
| Declining | Sinkende Umsätze, schrumpfende Margen, geringe Reinvestitionen | Restwert, Liquidationswert, Distress-Risiko | Intel |  
| Financial | Stark reguliert, Schulden als „Rohstoff“, Ertrag aus Zinsmarge und Provisionen | FCFE oder DDM statt FCFF, normalisierte Gewinne | JPMorgan |  
| Cyclical (nicht im Modell umgesetzt) | Stark schwankende Umsätze und Gewinne, konjunkturabhängig | FCFE, Dividenden, ROE | BMW |  

Die Zuordnung eines Unternehmens zu einem Unternehmenstyp erfolgt im Modell au-tomatisch über eine mehrstufige IF-Abfrage. Die folgende Tabelle zeigt die zugrundeliegende Bedingungslogik je Typ sowie konkrete Kennzahlen eines Beispielunterneh-mens, das die jeweiligen Bedingungen erfüllt. Die Schwellenwerte orientieren sich an den in Kapitel 3 definierten Kriterien nach Damodaran.  

| Typ | Abgrenzungslogik | Rev. Growth | EBIT-Marge | Beta | FCFF | Unternehmen |  
|-----|------------------|-------------|------------|------|------|-------------|  
| Young Growth | Rev. Growth > 20% AND EBIT < 0 | +27% | -93% | 2,8 | negativ | Rivian |  
| Growth | Rev. Growth > 10% AND EBIT > 0 | +122% | +54,7% | 1,7 | Positiv | NVIDIA |  
| Mature | 0% ≤ Rev. Growth ≤ 10% AND FCFF > 0 | +2% | 31,5% | 1,2 | Positiv | Apple |  
| Declining | Rev. Growth < 0% | -2% | -36,5% | 1,0 | Negativ | Intel |  
| Financial | Sector = Financial | - | - | - | - | JPMorgan |  

Die Klassifikation erfüllt im Modell zwei Funktionen: Die Branchenzugehörigkeit (Financial vs. nicht-financial) steuert die Wahl des Bewertungspfads, Finanzunternehmen werden über den FCFE-Pfad bewertet (Kapitel 5.2), alle übrigen über den FCFF-Pfad (Kapitel 5.1). Die lebenszyklusbasierte Einordnung (Young Growth, Growth, Mature, Declining) dient darüber hinaus der Interpretation der Bewertungsergebnisse und der Einschätzung der Modellgrenzen in Kapitel 9. Dass diese Logik zuverlässig funktioniert, zeigt die folgende Validierung: Um die Klassifikationslogik über Apple und QUALCOMM hinaus zu überprüfen, wurden vier weitere Unternehmen aus dem S&P 500 manuell getestet. Alle Kennzahlen beziehen sich auf das Geschäftsjahr FY2024 und stammen aus der Financial Modeling Prep API (vgl. Financial Modeling Prep). Microsoft (MSFT) weist in FY2024 ein Umsatzwachstum von 15,7 % und ein positives EBIT auf, gemäß der IF-Logik (Rev. Growth > 10 % AND EBIT > 0) klassifiziert das Modell Microsoft korrekt als Growth Company. Dies ist inhaltlich plausibel: Microsoft wächst durch Azu-re und AI-Dienste strukturell stärker als ein typisches Mature-Unternehmen und reinvestiert entsprechend. Nvidia (NVDA) mit einem Umsatzwachstum von 122 % und positivem EBIT erfüllt dieselbe Bedingung und wird ebenfalls als Growth klassifiziert – korrekt, da Nvidia trotz enormer Profitabilität noch stark in Kapazitäten investiert. Rivian Automotive (RIVN) mit negativem EBIT und hohem Umsatzwachstum wird korrekt als Young Growth eingestuft – konsistent mit der Einordnung in Tabelle 4.1, die Rivian bereits als Referenzbeispiel für diesen Typ nennt. Intel (INTC) schließlich, mit negativem Umsatzwachstum in FY2024, fällt unter die Declining-Bedingung (Rev. Growth < 0 %) – ebenfalls konsistent mit der Klassifikation in Tabelle 4.1. Alle vier Klassifikationen entsprechen der erwarteten Einordnung und bestätigen, dass die IF-Logik auch außerhalb der Hauptbeispiele zuverlässig funktioniert. Die genannten Wachstumsraten und EBIT-Werte entstammen den FY2024-Abschlüssen der jeweiligen Unternehmen, bezogen über FMP (vgl. Financial Modeling Prep; Stand: 08.04.2026).  

<br>  

## 5 DCF-Bewertung  
Dieses Kapitel beschreibt den vollständigen Ablauf einer DCF-Bewertung nach Damodaran als allgemeines Rezept – ohne konkrete Unternehmenszahlen. Ziel ist es, den Rechenweg so darzustellen, dass er auf jedes börsennotierte Unternehmen angewendet werden kann. Die Durchführung am konkreten Beispiel Apple erfolgt in Kapitel 7. Der Bewertungsweg hängt dabei von der Branchenzugehörigkeit ab: Für nicht-finanzielle Unternehmen wird FCFF verwendet (5.1), für Finanzunternehmen FCFE (5.2). Die automatische Zuordnung erfolgt auf Basis der in Kapitel 4 definierten IF-Logik.  

### 5.1 Bewertung nicht finanzieller Unternehmen (FCFF)  
Ergibt die Klassifikation, dass es sich um ein nicht-finanzielles Unternehmen handelt (Sector ≠ Financial), wird es über den FCFF-Pfad bewertet. Dieser Ansatz bildet den Standardfall des Modells und gilt für alle Unternehmen außerhalb des Finanzsektors. Bewertungsgröße ist der Free Cashflow to Firm (FCFF), der den Kapitalgebern insge-samt zur Verfügung steht und mit den gewichteten Kapitalkosten (WACC) diskontiert wird; das Ergebnis ist zunächst der Enterprise Value, aus dem über die Korrektur um nicht-operatives Vermögen und Schulden der Equity Value und schließlich der faire Aktienkurs abgeleitet wird. Die folgenden Abschnitte zeigen den hierfür erforderlichen Rechenweg in fünf Schritten: von der Erhebung der Rohdaten über die Eigenberechnung der Kennzahlen und die Projektion der Cashflows bis zur Terminal-Value-Berechnung und der Ableitung des fairen Aktienwertes. Die Durchführung am konkre-ten Beispiel Apple folgt in Kapitel 7.  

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
| Netto-Reinvestition | $$\text{CapEx} - \text{D\&A} + \Delta \text{Working Capital}$$ | Tatsächlich gebundenes Kapital für künftiges Wachstum |  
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
| Cost of Equity_stable | $$\text{Risk-Free Rate} + \beta_{\text{stable}} \cdot ERP \; (\beta=1{,}0)$$ | Eigenkapitalkosten der stabilen Phase |  
| WACC_stable | $$\text{EK-Quote} \cdot \text{Cost of Equity} + \text{FK-Quote} \cdot \text{Cost of Debt}$$ | WACC der stabilen Phase |  
| Nicht-operatives Vermögen | $$\text{Cash} + \text{Short-Term Investments} + \text{Long-Term Investments}$$ | Später zum Equity Value addiert |  






## Autor
**Philipp Eichner** – Student Wirtschaftsinformatik

