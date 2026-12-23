from comun import *

ROSA = colors.HexColor("#6A4C93")


def ascolta(items):
    s = [sec("Da ascoltare e da vedere")]
    s += tabla([["Tipo", "Qué", "Por qué"]] + items, [22, 58, 90])
    return s



def ascolta_qr(items, clave):
    """items: [tipo, qué, por qué, url]. Agrega una columna con QR para escanear con el celular."""
    from reportlab.platypus import Table
    s = [sec("Da ascoltare e da vedere"),
         Paragraph("<i>Escaneá el QR con la cámara del celular.</i>", INFO)]
    data = [[Paragraph("<b>Tipo</b>", C), Paragraph("<b>Qué</b>", C), Paragraph("<b>Por qué</b>", C), Paragraph("<b>QR</b>", C)]]
    for i, (t, q, w, url) in enumerate(items):
        data.append([Paragraph(t, C), Paragraph(q, C), Paragraph(w, C), qr_img(url, f"{clave}_{i}", 18 * mm)])
    tb = Table(data, colWidths=[20 * mm, 52 * mm, 76 * mm, 22 * mm], hAlign="LEFT")
    tb.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, LINEA), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                            ("BACKGROUND", (0, 0), (-1, 0), GRIS), ("ALIGN", (3, 0), (3, -1), "CENTER")]))
    return s + [tb, Spacer(1, 6)]


YT = "https://www.youtube.com/results?search_query="
COMMONS = "https://commons.wikimedia.org/w/index.php?search="

ASCOLTA_QR = {
9: [["Canción", "<b>Don Raffaè</b> — Fabrizio De André (1990)", "El estribillo es un elogio al café napolitano: <i>\"Ah, che bell' 'o cafè...\"</i> (en dialecto napolitano).", YT + "Fabrizio+De+Andr%C3%A9+Don+Raffa%C3%A8"],
    ["Canción", "<b>Il caffè della Peppina</b> (Zecchino d'Oro, 1971)", "Canción infantil, pegadiza y muy clara: ideal para fijar vocabulario del café.", YT + "Il+caff%C3%A8+della+Peppina"],
    ["Video", "Easy Italian: pedir en un bar", "Gente real pidiendo <i>un caffè, un cornetto</i>... con subtítulos en italiano.", YT + "Easy+Italian+bar+caff%C3%A8+ordinare"],
    ["Película", "<b>Benvenuti al Sud</b> — Luca Miniero (2010)", "Comedia: un milanés trasladado a un pueblo cerca de Nápoles. Mucha comida, mucho café.", YT + "Benvenuti+al+Sud+trailer"],
    ["Fotos", "Gran Caffè Gambrinus, Napoli", "El bar de la Lettura.", COMMONS + "Gran+Caff%C3%A8+Gambrinus"],
    ["Fotos", "Mont-Saint-Michel", "El monumento del ej. 8 de la tarea (ver Lo sapevi).", COMMONS + "Mont-Saint-Michel"]],
10: [["Canción", "<b>Viva la pappa col pomodoro</b> — Rita Pavone (1964)", "Clásica y pegadiza: la <i>pappa col pomodoro</i> es una sopa toscana de pan y tomate.", YT + "Rita+Pavone+Viva+la+pappa+col+pomodoro"],
    ["Película", "<b>Pranzo di Ferragosto</b> — Gianni Di Gregorio (2008)", "Un almuerzo de feriado en Roma con cuatro señoras mayores: comida casera y conversación lenta y clara.", YT + "Pranzo+di+Ferragosto+trailer"],
    ["Video", "Easy Italian: qué comen los italianos", "Entrevistas en la calle sobre <i>colazione, pranzo e cena</i>, con subtítulos.", YT + "Easy+Italian+colazione+pranzo+cena"],
    ["Fotos", "Bistecca alla fiorentina", "La del Lo sapevi: gruesa y jugosa.", COMMONS + "Bistecca+alla+fiorentina"]],
11: [["Película", "<b>La cena</b> — Ettore Scola (1998)", "Toda la película pasa en una noche, dentro de un restaurante de Roma: pedidos, mozos y mesas.", YT + "La+cena+Ettore+Scola+1998"],
    ["Canción", "<b>Tu vuò fà l'americano</b> — Renato Carosone (1956)", "Se burla del italiano que imita a los americanos. Ritmo contagioso; está en dialecto napolitano.", YT + "Renato+Carosone+Tu+vu%C3%B2+f%C3%A0+l%27americano"],
    ["Video", "Easy Italian: ordinare al ristorante", "Cómo se pide en un restaurante real, con subtítulos.", YT + "Easy+Italian+ordinare+al+ristorante"],
    ["Fotos", "Spaghetti alla carbonara", "La receta romana original, sin crema.", COMMONS + "Spaghetti+alla+carbonara"]],
12: [["Canción", "<b>Ma che bontà</b> — Mina (1977)", "Una lista de comidas cantada con humor: ideal para el vocabulario de la lezione 3.", YT + "Mina+Ma+che+bont%C3%A0"],
    ["Película", "<b>Pane e cioccolata</b> — Franco Brusati (1974)", "Nino Manfredi es un italiano que trabaja de mozo en Suiza: restaurantes, pedidos y mucha comedia.", YT + "Pane+e+cioccolata+Nino+Manfredi"],
    ["Video", "Easy Italian: pagare al bar", "Cómo se pide y se paga en un bar real: <i>cassa, scontrino, banco</i>.", YT + "Easy+Italian+bar+scontrino"],
    ["Fotos", "Coppa piacentina", "La <i>coppa</i> (nuestra bondiola) del Lo sapevi.", COMMONS + "Coppa+piacentina"]],
13: [["Canción", "<b>Una casetta in Canadà</b> — Carla Boni (1957)", "Canción alegre sobre una casita con jardín: vocabulario de la casa y melodía fácil de seguir.", YT + "Una+casetta+in+Canad%C3%A0+Carla+Boni"],
    ["Canción", "<b>Azzurro</b> — Adriano Celentano (1968)", "Un verano solo en la ciudad: <i>il pomeriggio è troppo azzurro...</i> Uno de los clásicos más cantados de Italia.", YT + "Adriano+Celentano+Azzurro"],
    ["Película", "<b>La grande bellezza</b> — Paolo Sorrentino (2013)", "Roma desde las terrazas y los palazzi del centro. Ganó el Oscar a mejor película extranjera.", YT + "La+grande+bellezza+trailer"],
    ["Fotos", "Quartieri Spagnoli, Napoli", "Los palazzi con balcones de la Lettura.", COMMONS + "Quartieri+Spagnoli+Napoli"]],
}

ASCOLTA = {
1: [["Canción", "<b>Ciao ciao</b> — La Rappresentante di Lista (Sanremo 2022)", "Repite <i>ciao</i> en todos los tonos: saludo y despedida."],
    ["YouTube", "Canal <b>Easy Italian</b>", "Entrevistas en la calle con subtítulos en italiano. Buscá videos donde la gente se presenta."],
    ["YouTube", "Canal <b>Learn Italian with Lucrezia</b>", "Videos cortos de alfabeto, pronunciación y saludos."]],
2: [["Canción", "<b>L'italiano</b> — Toto Cutugno (1983)", "El estribillo es puro <i>essere</i>: <i>\"sono un italiano, un italiano vero\"</i>."],
    ["Película", "<b>La vita è bella</b> — Roberto Benigni (1997)", "Clásica, y la primera parte tiene muchas presentaciones y saludos. Ganó el Oscar a mejor película extranjera."]],
3: [["Canción", "<b>50 Special</b> — Lunapop (1999)", "Sobre andar en Vespa por las colinas de Bologna: <i>\"...se hai una Vespa Special\"</i> (con <i>avere</i>)."],
    ["Película", "<b>Vacanze romane</b> (<i>Roman Holiday</i>, 1953)", "Audrey Hepburn y Gregory Peck recorren Roma en Vespa. Está en inglés, pero es la escena más famosa de la Vespa."]],
4: [["Película", "<b>Pane e tulipani</b> — Silvio Soldini (2000)", "Una mujer se queda sola en Venecia: conversaciones cotidianas, formales e informales."],
    ["YouTube", "Buscá <i>\"Canal Grande vaporetto\"</i>", "Recorridos en vaporetto por el Canal Grande: el Ponte di Rialto y San Marco de la Lettura."]],
5: [["Canción", "<b>Piazza Grande</b> — Lucio Dalla (1972)", "Dalla era de Bologna. Letra lenta y clara, con muchos verbos en presente."],
    ["Canción", "<b>Bologna</b> — Francesco Guccini (1981)", "Un retrato de la ciudad de la Lettura."],
    ["Práctica", "Contá del 20 al 100 de 10 en 10, y después de 7 en 7", "Para fijar los números: <i>ventuno, ventotto, trentacinque...</i>"]],
6: [["Película", "<b>La classe operaia va in paradiso</b> — Elio Petri (1971)", "La vida de Lulù, un <i>operaio</i> en una fábrica. Palma de Oro en Cannes, 1972."],
    ["Película", "<b>Ferrari</b> — Michael Mann (2023)", "Enzo Ferrari en Modena, en 1957. Está en inglés, pero muestra la Motor Valley de la Lettura."]],
7: [["Canción", "<b>Nel blu dipinto di blu (Volare)</b> — Domenico Modugno (1958)", "Modugno era de Polignano a Mare, en Puglia; ahí tiene una estatua. Una de las canciones italianas más famosas del mundo."],
    ["Película", "<b>Mine vaganti</b> — Ferzan Özpetek (2010)", "Una familia con una fábrica de pasta en Lecce: trabajo, familia y Puglia."]],
8: [["Canción", "<b>Via con me</b> — Paolo Conte (1981)", "Juego de palabras: acá <i>via</i> no es \"calle\" sino \"lejos\" (<i>vieni via con me</i> = vení conmigo, vámonos)."],
    ["Película", "<b>Il postino</b> — Michael Radford y Massimo Troisi (1994)", "Un cartero de una isla del sur lleva las cartas a Pablo Neruda: direcciones, conversaciones y mucho italiano lento y claro."],
    ["Práctica", "Decí en voz alta tu dirección, tu mail y tu número", "<i>Abito a Córdoba, in via... · ...chiocciola gmail punto com · tre – cinque – uno...</i>"]],
}


def ejercicios(items):
    s = [sec("Mettiti alla prova")]
    s += [Paragraph(q, B, bulletText=f"{i+1}.") for i, (q, a) in enumerate(items)]
    s += [Paragraph("<i>Soluciones al final de la carpeta.</i>", INFO)]
    return s


ESERCIZI = {
1: [("Completá: <i>Come ti ____? — Mi ____ Luca.</i>", "chiami · chiamo"),
    ("Preguntá el nombre en forma formal.", "Come si chiama?"),
    ("Escribí en letras: 7 · 13 · 18 · 20.", "sette · tredici · diciotto · venti"),
    ("¿Qué saludo usás a las 23 h para ir a dormir? ¿Y al llegar a una oficina a las 10 h?", "Buonanotte · Buongiorno"),
    ("Deletreá <i>Roma</i> y tu apellido.", "erre – o – emme – a"),
    ("Completá: <i>noi ci ____ · loro si ____</i>.", "chiamiamo · chiamano")],
2: [("Completá con <i>essere</i>: <i>Io ____ argentino. Tu ____ di Roma? Lei ____ inglese.</i>", "sono · sei · è"),
    ("Pasá al femenino: italiano · francese · tedesco · cinese.", "italiana · francese · tedesca · cinese"),
    ("Hacé negativa: <i>Sono spagnolo.</i>", "Non sono spagnolo."),
    ("¿<i>e</i> o <i>è</i>?: <i>Paolo __ Vito · Vito __ di Firenze.</i>", "e · è"),
    ("Corregí: <i>Sono di Italia.</i>", "Sono italiano / italiana."),
    ("¿Cómo suenan? <i>cena · chiamo · gelato · spaghetti · famiglia · pesce</i>",
     "\"chena\" · \"kiamo\" · \"yelato\" · \"spaguetti\" · \"famiglia\" (gli ≈ ll de España) · \"peshe\"")],
3: [("<i>un / uno / una / un'</i>: __ zaino · __ penna · __ agenda · __ libro · __ studente · __ amica.", "uno · una · un' · un · uno · un'"),
    ("Completá con <i>avere</i>: <i>Io ____ un quaderno. Tu ____ una penna? Marco ____ uno zaino.</i>", "ho · hai · ha"),
    ("¿Masculino o femenino? chiave · lezione · matita · dizionario · studente.", "f · f · f · m · m"),
    ("Traducí: <i>No tengo un diccionario.</i>", "Non ho un dizionario."),
    ("¿Por qué <i>ho</i> lleva h si no suena?", "Para distinguirlo de <i>o</i> (o).")],
4: [("Pasá a formal: <i>Come ti chiami? · Di dove sei? · Hai un documento? · Puoi ripetere?</i>",
     "Come si chiama? · Di dov'è? · Ha un documento? · Può ripetere?"),
    ("Femenino: attore · scrittore · direttore.", "attrice · scrittrice · direttrice"),
    ("En el hotel: \"Tengo una reserva\".", "Ho una prenotazione."),
    ("¿Qué se responde a <i>Grazie</i>?", "Prego."),
    ("¿Qué diferencia hay entre <i>il foglio</i> y <i>la foglia</i>?", "il foglio = hoja de papel · la foglia = hoja de árbol")],
5: [("Conjugá: io (parlare) · tu (studiare) · lei (abitare) · tu (cercare) · tu (pagare).", "parlo · studi · abita · cerchi · paghi"),
    ("Escribí: 21 · 38 · 43 · 77 · 100.", "ventuno · trentotto · quarantatré · settantasette · cento"),
    ("<i>questo / questa / questi / queste</i>: __ è Marco · __ è Anna · __ sono Marco e Luca · __ sono Anna e Sofia.",
     "Questo · Questa · Questi · Queste"),
    ("Preguntá la edad en informal y en formal.", "Quanti anni hai? · Quanti anni ha?"),
    ("Corregí las mayúsculas: <i>sono argentino, di córdoba. parlo Spagnolo.</i>", "Sono argentino, di Córdoba. Parlo spagnolo."),
    ("Respondé: <i>Perché studi l'italiano?</i>", "Libre. Ej.: Perché amo l'Italia. / Perché ho una bisnonna italiana.")],
6: [("<i>il / lo / l' / la</i>: __ cameriere · __ studente · __ operaio · __ segretaria · __ insegnante · __ zaino.",
     "il · lo · l' · la · l' · lo"),
    ("Completá con <i>fare</i>: <i>Io ____ l'ingegnere. Tu che lavoro ____? Lei ____ la cuoca.</i>", "faccio · fai · fa"),
    ("¿Dónde trabajan? il cuoco · l'infermiere · il commesso · l'impiegato.", "ristorante · ospedale · negozio · ufficio"),
    ("Femenino: cameriere · commesso · dottore · gelataio.", "cameriera · commessa · dottoressa · gelataia"),
    ("Decí tu trabajo con <i>fare</i> y con <i>essere</i>.", "Ej.: Faccio lo stagista / Sono stagista (= pasante).")],
7: [("Conjugá: noi (lavorare) · voi (abitare) · loro (parlare) · noi (cercare) · loro (essere) · voi (avere) · loro (fare).",
     "lavoriamo · abitate · parlano · cerchiamo · sono · avete · fanno"),
    ("<i>a</i> o <i>in</i>: <i>Abito __ Córdoba. Lavoro __ Argentina. Isabella lavora __ Lecce, __ Puglia. Abito __ via Roma.</i>",
     "a · in · a · in · in"),
    ("Concordá el adjetivo: un ragazzo (italiano) · una ragazza (italiano) · una città (grande) · una vita (straordinario).",
     "italiano · italiana · grande · straordinaria"),
    ("Corregí: <i>Lui lavori in Francia.</i>", "Lui lavora in Francia."),
    ("Traducí: <i>A los 30 años.</i> · <i>Nací en Córdoba, en Argentina.</i>", "A 30 anni. · Sono nato a Córdoba, in Argentina."),
    ("¿<i>e</i> o <i>ed</i>?: <i>Isabella ha 22 anni __ è una cuoca.</i>", "ed")],
8: [("Pasá a formal: <i>Abiti a Roma? · Qual è il tuo indirizzo? · Che lavoro fai? · Quanti anni hai?</i>",
     "Abita a Roma? · Qual è il Suo indirizzo? · Che lavoro fa? · Quanti anni ha?"),
    ("<i>a</i>, <i>in</i> o nada: <i>Abito __ Córdoba. Abito __ via Corrientes 334. Il mio indirizzo è __ via Massa 14. Abito __ Stati Uniti.</i>",
     "a · in · (nada) · negli"),
    ("Leé en voz alta: <i>mario.rossi@gmail.com</i> y <i>www.dieci.it</i>",
     "mario punto rossi chiocciola gmail punto com · vu vu vu punto dieci punto it"),
    ("Completá con <i>tuo / tua / Suo / Sua</i>: <i>Qual è la __ mail?</i> (informal) · <i>Qual è il __ indirizzo?</i> (formal)", "tua · Suo"),
    ("¿<i>via</i>, <i>viale</i>, <i>corso</i> o <i>piazza</i>? Una plaza · una calle común · una avenida con árboles · la avenida principal.",
     "piazza · via · viale · corso"),
    ("Traducí: <i>Quisiera inscribirme a un curso de italiano.</i>", "Vorrei iscrivermi a un corso di italiano.")],
9: [("Pasá al plural: cornetto · bicchiere · pasta · lezione · caffè · bar · yogurt.",
     "cornetti · bicchieri · paste · lezioni · caffè · bar · yogurt"),
    ("Completá con <i>prendere</i>: <i>Io ____ un caffè. Tu che cosa ____? Noi ____ due cappuccini. Loro ____ una spremuta.</i>",
     "prendo · prendi · prendiamo · prendono"),
    ("Escribí el precio en letras: 1,50 € · 2,90 € · 3,30 € · 0,80 €.",
     "un euro e cinquanta · due euro e novanta · tre euro e trenta · ottanta centesimi"),
    ("¿<i>Spremuta</i> o <i>succo</i>? Naranjas exprimidas en el momento · jugo de botella.", "spremuta · succo"),
    ("En el bar: pedí un cornetto y un cappuccino para vos y preguntá cuánto es.",
     "Per me un cornetto e un cappuccino, per favore. Quant'è?"),
    ("Respondé <i>Come stai?</i> si estás muy bien · más o menos · mal.", "Benissimo / Molto bene, grazie · Così così · Male"),
    ("Corregí: <i>A colazione mangio un biscotti.</i>", "A colazione mangio un biscotto / i biscotti / dei biscotti.")],
10: [("Invertí el adjetivo (masc. ↔ fem.): <i>vino bianco → carne ___ · pranzo abbondante → cena ___ · cibo biologico → frutta ___ · formaggio fresco → insalata ___</i>",
      "bianca · abbondante · biologica · fresca"),
     ("¿<i>Anche</i> o <i>invece</i>? <i>Io bevo vino rosso, ___ Marta beve vino bianco. · Paolo è vegetariano e ___ Lucia non mangia carne.</i>",
      "invece · anche"),
     ("Conjugá <i>mangiare</i>: io · tu · lei · noi · loro.", "mangio · mangi · mangia · mangiamo · mangiano"),
     ("Traducí: <i>Desayuno a las 7. · Almuerzo a la una. · Ceno a las 9.</i>",
      "Faccio colazione alle sette. · Pranzo all'una. · Ceno alle nove."),
     ("Escribí: 30 años · 31 años · 38 años.", "trent'anni · trentun anni · trentotto anni"),
     ("¿<i>Fresco</i> o <i>freddo</i>? una birra ___ · un vino bianco ___ (10 °C) · una mozzarella ___ (recién hecha).",
      "fredda · fresco · fresca")],
11: [("Artículo plural: il pomodoro · l'affettato · lo spaghetto · la patata · l'insalata · lo zaino · il cameriere · l'acqua.",
      "i pomodori · gli affettati · gli spaghetti · le patate · le insalate · gli zaini · i camerieri · le acque"),
     ("Completá con <i>volere</i>: <i>Io non ___ il primo. Voi ___ ordinare? Loro ___ il dolce. Tu ___ un caffè?</i>",
      "voglio · volete · vogliono · vuoi"),
     ("Completá con <i>potere</i>: <i>Io non ___ mangiare dolci. Noi ___ ordinare adesso. Lei ___ prendere la parmigiana.</i>",
      "posso · possiamo · può"),
     ("Ordená el menú: tiramisù · bruschetta · bistecca · lasagne · patate fritte.",
      "antipasto: bruschetta · primo: lasagne · secondo: bistecca · contorno: patate fritte · dolce: tiramisù"),
     ("Pedí una botella de agua sin gas y la cuenta.", "Una bottiglia d'acqua naturale, per favore. · Il conto, per favore."),
     ("Te dicen <i>In bocca al lupo!</i> antes de un examen. ¿Qué respondés?", "Crepi! (o Crepi il lupo!)")],
12: [("Ordená el diálogo: <i>Per quando? · Pronto? · A che nome? · Pronto, vorrei prenotare un tavolo per due. · Per oggi a pranzo. · Gherardi.</i>",
      "Pronto? → Pronto, vorrei prenotare un tavolo per due. → Per quando? → Per oggi a pranzo. → A che nome? → Gherardi."),
     ("¿<i>Prego</i> o <i>per favore</i>? 1. El mozo te muestra la mesa. 2. Pedís el menú. 3. Te dan las gracias. 4. Pedís la cuenta.",
      "Prego · Per favore · Prego · Per favore"),
     ("Uní el verbo: <i>pagare · ordinare · bere · prenotare</i> → un tavolo · con la carta · da mangiare · acqua frizzante.",
      "prenotare un tavolo · pagare con la carta · ordinare da mangiare · bere acqua frizzante"),
     ("¿Cómo pedís la cuenta en el bar y en el restaurante?", "Al bar: Quant'è? · Al ristorante: Il conto, per favore."),
     ("Completá con <i>a</i> + artículo: <i>pizza ___ funghi · spaghetti ___ carbonara · cornetto ___ cioccolato · tè ___ limone</i>",
      "ai · alla · al · al"),
     ("Escribí los ordinales del 1.º al 10.º.", "primo, secondo, terzo, quarto, quinto, sesto, settimo, ottavo, nono, decimo")],
13: [("Escribí el contrario: nuovo · economico · silenzioso · piccolo · alto · bello · pulito · comodo.",
      "vecchio · caro · rumoroso · grande · basso · brutto · sporco · scomodo"),
     ("Conjugá <i>dormire</i>: io · tu · lei · noi · voi · loro.", "dormo · dormi · dorme · dormiamo · dormite · dormono"),
     ("¿En qué stanza? cucinare · guardare la TV · dormire · fare la doccia.", "cucina · soggiorno · camera da letto · bagno"),
     ("Traducí: <i>Me ducho a las 7. · Me baño a la noche.</i>", "Faccio la doccia alle sette. · Faccio il bagno la sera."),
     ("¿<i>In centro</i> o <i>in periferia</i>? Una villetta con giardino, lontano dal centro.", "in periferia"),
     ("Corregí: <i>Abito in un palazzo, è un palacio molto bello.</i>", "Abito in un palazzo: è un edificio molto bello (palazzo = edificio).")],
}


def soluciones():
    s = [h1("Anexo — Soluciones"), info("Respuestas de <i>Mettiti alla prova</i>.")]
    for n, items in ESERCIZI.items():
        s += [h2(f"Clase {n}")]
        s += tabla([["N.º", "Respuesta"]] + [[str(i + 1), a] for i, (q, a) in enumerate(items)], [12, 158])
    return s
