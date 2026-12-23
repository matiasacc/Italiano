from comun import *


def lettura(titulo, cuerpo, glosario, domande, sap=None):
    s = [sec("Lettura"), h2(titulo)]
    for par in cuerpo:
        s.append(p(par))
    s += tabla([["Parola", "Significado"]] + glosario, [48, 122])
    s += [p("<b>Domande:</b>")] + [Paragraph(q, B, bulletText=f"{i+1}.") for i, q in enumerate(domande)]
    s.append(Spacer(1, 4))
    if sap:
        s += sapevi(sap)
    return s


def dialogo(lineas):
    return "<br/>".join(f"<b>{a}:</b> {b}" for a, b in lineas)


def esc(t):
    return f"<i>{t}</i>"


LETTURE = {
1: lettura("Alla stazione Termini, a Roma",
    [esc("Mattina. Stazione Termini, Roma. Una signora e un signore aspettano il treno."),
     dialogo([("Giulia", "Buongiorno!"), ("Marco", "Buongiorno, signora. Scusi, come si chiama?"),
              ("Giulia", "Mi chiamo Giulia Ferri. E Lei?"), ("Marco", "Marco Bianchi. Piacere!"),
              ("Giulia", "Piacere mio! Scusi, il treno per Firenze?"), ("Marco", "Binario otto."),
              ("Giulia", "Grazie! Arrivederci!"), ("Marco", "Arrivederci, signora!")]),
     esc("Pomeriggio. Due ragazzi al binario."),
     dialogo([("Luca", "Ciao! Io mi chiamo Luca. E tu, come ti chiami?"), ("Sofia", "Sofia."),
              ("Luca", "Come, scusa?"), ("Sofia", "Sofia. Esse – o – effe – i – a."),
              ("Luca", "Ah, Sofia! Piacere! Il tuo treno? Binario sedici?"), ("Sofia", "No, diciassette!"),
              ("Luca", "Il mio è il binario dodici. Ciao, Sofia! Buon viaggio!"), ("Sofia", "Grazie, ciao!")]),
     esc("Sera. Sofia è a Firenze e telefona alla mamma."),
     dialogo([("Mamma", "Pronto?"), ("Sofia", "Ciao, mamma! Sono Sofia."), ("Mamma", "Ciao, amore! Buonasera!"),
              ("Sofia", "Sono a Firenze. Tutto bene!"), ("Mamma", "Bene! Buonanotte, Sofia."),
              ("Sofia", "Buonanotte, mamma! Ciao ciao!")])],
    [["aspettare il treno", "esperar el tren"], ["il binario", "andén"], ["per Firenze", "para / hacia Florencia"],
     ["il tuo / il mio", "el tuyo / el mío"], ["Buon viaggio!", "¡Buen viaje!"], ["telefonare", "llamar por teléfono"],
     ["Pronto?", "¿Hola? (al atender el teléfono)"], ["Tutto bene!", "¡Todo bien!"]],
    ["¿Marco y Giulia se tratan de <i>tu</i> o de <i>Lei</i>? ¿Qué palabras lo muestran?",
     "¿Cómo se deletrea <i>Sofia</i>? ¿De qué andén sale su tren?",
     "¿Por qué Sofia y la mamma dicen <i>Buonanotte</i> y no <i>Buonasera</i> al final?"],
    "Roma Termini es la estación de tren más grande de Italia. Su nombre viene de las <i>Terme di Diocleziano</i>, "
    "unas termas romanas que están justo al lado. <i>Pronto?</i> significa literalmente \"¿listo?\": así se atiende el teléfono en Italia."),

2: lettura("Italiani famosi: di dove sono?",
    ["Leonardo da Vinci è italiano. È di Vinci, un piccolo paese vicino a Firenze. "
     "Galileo Galilei è di Pisa, la città della torre. Dante Alighieri è di Firenze. "
     "Cristoforo Colombo è di Genova. Maria Montessori è italiana, di Chiaravalle, nelle Marche. "
     "Sophia Loren è di Roma.",
     esc("Prima lezione in una scuola di lingue a Firenze."),
     dialogo([("Hans", "Ciao! Sono Hans. Sono tedesco, di Berlino. E tu?"),
              ("Mei", "Io sono Mei. Sono cinese, di Pechino. E lei? Di dov'è?"),
              ("Hans", "Lei è Katy. È americana, di Chicago."),
              ("Mei", "E l'insegnante? È di Firenze?"),
              ("Hans", "No, non è di Firenze. È italiano, ma è di Napoli."),
              ("Mei", "E tu, Pablo, sei spagnolo?"),
              ("Pablo", "No, non sono spagnolo! Sono argentino, di Córdoba.")]),
     "E Lionel Messi? Non è italiano: è argentino, di Rosario. E tu? Di dove sei? "
     "Io sono argentino, di Córdoba. Non sono italiano... ma studio l'italiano!"],
    [["piccolo / piccola", "pequeño/a"], ["il paese", "pueblo (y también país)"], ["vicino a", "cerca de"],
     ["la torre", "torre"], ["prima lezione", "primera clase"], ["ma", "pero"]],
    ["¿De dónde son Galileo y Colombo?", "¿El profesor es de Florencia? ¿De dónde es?",
     "Presentate como Pablo, en las dos formas (<i>di</i> + ciudad y nacionalidad)."],
    "<i>da Vinci</i> no es un apellido: significa \"de Vinci\", el pueblo donde nació Leonardo. "
    "En esa época mucha gente se identificaba por su lugar de origen."),

3: lettura("Una Vespa e uno zaino",
    ["Marco è uno studente di Pontedera, in Toscana. Ha diciannove anni e ha una Vespa: una Vespa blu, vecchia ma bellissima. "
     "Ogni mattina Marco va a scuola in Vespa.",
     "Nello zaino Marco ha un libro di inglese, un quaderno, una penna, una matita, un evidenziatore e un'agenda. "
     "E ha una chiave: la chiave della Vespa! Marco non ha un dizionario: ha una chiave USB con un dizionario.",
     esc("In classe, prima della lezione."),
     dialogo([("Anna", "Ciao, Marco! Hai una penna?"), ("Marco", "Sì, ho una penna e una matita. Ecco!"),
              ("Anna", "Grazie! E hai un dizionario?"), ("Marco", "No, non ho un dizionario. Ho una chiave USB!"),
              ("Anna", "Una chiave USB? Bravo! E la Vespa?"), ("Marco", "La Vespa è fuori. Ho uno zaino, una Vespa... e una lezione di inglese!")]),
     "A Pontedera c'è la fabbrica della Piaggio, e c'è anche un museo: il Museo Piaggio. "
     "Per Marco, la Vespa non è una moto: è un'amica."],
    [["blu", "azul"], ["vecchia", "vieja"], ["ogni mattina", "cada mañana"], ["va a scuola", "va a la escuela"],
     ["la chiave della Vespa", "la llave de la Vespa"], ["Ecco!", "¡Aquí tenés! / ¡Tomá!"], ["fuori", "afuera"],
     ["c'è", "hay (singular)"]],
    ["¿Cuántos años tiene Marco y de dónde es?", "Hacé la lista de lo que Marco tiene en la mochila, con su artículo.",
     "¿Marco tiene diccionario? ¿Qué tiene en su lugar?"],
    "Piaggio fabrica la Vespa en <b>Pontedera</b> desde 1946. Cuentan que, al ver el prototipo, "
    "Enrico Piaggio dijo <i>\"Sembra una vespa!\"</i> (\"¡Parece una avispa!\"), por la forma y por el ruido del motor."),

4: lettura("In un hotel a Venezia",
    [esc("Sera. Una turista arriva in un hotel vicino a Piazza San Marco."),
     dialogo([("Receptionist", "Buonasera, signora!"), ("Turista", "Buonasera. Ho una prenotazione."),
              ("Receptionist", "Come si chiama?"), ("Turista", "Ana López."),
              ("Receptionist", "Come, scusi? Può ripetere?"), ("Turista", "López. Elle – o – pi – e – zeta."),
              ("Receptionist", "Grazie. Lei è spagnola?"), ("Turista", "No, sono argentina, di Mendoza."),
              ("Receptionist", "Ha un documento, per favore?"), ("Turista", "Sì, il passaporto. Va bene?"),
              ("Receptionist", "Certo. Camera quattordici. Ecco la chiave."),
              ("Turista", "Grazie. Scusi, come si dice <i>góndola</i> in italiano?"),
              ("Receptionist", "Si dice <i>gondola</i>, con l'accento sulla o. Prego, e buona permanenza!")]),
     esc("La mattina dopo."),
     dialogo([("Turista", "Buongiorno! Scusi, ha una mappa di Venezia?"),
              ("Receptionist", "Buongiorno, signora López! Sì, ecco una mappa. Questo è il Canal Grande, questo è il Ponte di Rialto."),
              ("Turista", "E Piazza San Marco?"), ("Receptionist", "È qui, vicino all'hotel. Cinque minuti!"),
              ("Turista", "Perfetto, grazie mille!"), ("Receptionist", "Prego! Buona giornata!")]),
     "Venezia è una città speciale: non ha macchine. Ha canali, ponti e gondole. "
     "Il canale più famoso è il Canal Grande; il ponte più famoso è il Ponte di Rialto; "
     "la piazza più famosa è Piazza San Marco. A Venezia l'autobus è una barca: il vaporetto."],
    [["Certo.", "Claro."], ["Buona permanenza!", "¡Que disfrute la estadía!"], ["la mattina dopo", "a la mañana siguiente"],
     ["grazie mille", "muchísimas gracias"], ["Buona giornata!", "¡Que tenga un buen día!"], ["la macchina", "auto"],
     ["il ponte", "puente"], ["più famoso/a", "más famoso/a"], ["la barca", "barco, bote"]],
    ["Buscá en los diálogos todas las frases en registro formal (<i>Lei</i>).", "¿De dónde es la turista? ¿En qué habitación está?",
     "¿Por qué <i>la mappa</i> es un buen ejemplo de la clase 1?"],
    "Venecia está construida sobre más de 100 islas pequeñas en una laguna, unidas por más de 400 puentes. "
    "Las calles se llaman <i>calli</i> y en el centro histórico no circulan autos: todo se mueve a pie o en barco."),

5: lettura("Una studentessa a Bologna",
    ["Mi chiamo Valentina, ho ventiquattro anni e sono argentina, di Córdoba. "
     "Abito a Bologna e studio ingegneria all'università. Abito in un appartamento con due amiche, vicino a Piazza Maggiore.",
     "Perché studio a Bologna? Perché l'Università di Bologna è antichissima: è del 1088! "
     "È l'università più antica del mondo occidentale. E poi Bologna è bellissima: ha molti chilometri di portici "
     "e due torri famose, la Garisenda e la torre degli Asinelli. La torre degli Asinelli è alta quasi cento metri.",
     "Parlo spagnolo, inglese e un po' di italiano. Il mio amico Matteo è di Bologna: parla molto, mangia molto e ama la sua città.",
     dialogo([("Matteo", "Valentina, quanti anni hai?"), ("Valentina", "Ventiquattro. E tu?"),
              ("Matteo", "Ventisei. Perché studi ingegneria?"), ("Valentina", "Perché amo le macchine e le moto. E tu, che cosa studi?"),
              ("Matteo", "Studio lettere. Ma lavoro anche: il sabato faccio il cameriere."),
              ("Valentina", "Studi e lavori? Bravo!")]),
     "E tu, che lingue parli? Perché studi l'italiano?"],
    [["l'appartamento", "departamento"], ["antichissima", "antiquísima"], ["e poi", "y además"],
     ["i portici", "soportales, galerías cubiertas"], ["alta quasi cento metri", "de casi cien metros de alto"],
     ["un po' di", "un poco de"], ["molto", "mucho"], ["lettere", "Letras (la carrera)"], ["il sabato", "los sábados"]],
    ["¿Cuántos años tiene Valentina, de dónde es y qué estudia?", "Nombrá dos razones por las que estudia en Bologna.",
     "Respondé vos: <i>Quanti anni hai? Che lingue parli? Perché studi l'italiano?</i>"],
    "a Bologna la llaman <i>la Dotta, la Grassa e la Rossa</i>: \"la Docta\" por la universidad, "
    "\"la Gorda\" por la comida (de ahí la salsa <i>bolognese</i>, que allá se llama <i>ragù</i>) y \"la Roja\" por el color de sus techos. "
    "Sus pórticos son Patrimonio de la UNESCO desde 2021."),

6: lettura("La Motor Valley",
    ["Luca abita a Modena, in Emilia-Romagna. Ha trentadue anni e fa l'operaio in una fabbrica famosa: la Ferrari, a Maranello. "
     "Sua sorella Chiara è ingegnere: lavora alla Ducati, a Bologna, e disegna le moto.",
     "Enzo Ferrari è di Modena. Da giovane fa il pilota, poi fonda la sua azienda. "
     "Il simbolo della Ferrari è il cavallino rampante, nero su sfondo giallo: il giallo è il colore di Modena.",
     esc("Un giornalista intervista Luca davanti alla fabbrica."),
     dialogo([("Giornalista", "Buongiorno! Lei lavora qui?"), ("Luca", "Sì, faccio l'operaio alla Ferrari."),
              ("Giornalista", "Un lavoro interessante?"), ("Luca", "Sì, molto! La Ferrari è la passione di tutta l'Italia."),
              ("Giornalista", "E la Sua famiglia?"), ("Luca", "Mio padre fa il meccanico, mia madre è insegnante. E mia sorella fa l'ingegnere alla Ducati."),
              ("Giornalista", "Una famiglia di motori!"), ("Luca", "Sì! Qui in Emilia-Romagna i motori sono una tradizione.")]),
     "Anche Ferruccio Lamborghini è di questa zona. Prima fa i trattori, poi fa le macchine sportive. "
     "Ferrari, Lamborghini, Maserati, Ducati: tutte qui, in pochi chilometri."],
    [["sua sorella", "su hermana"], ["l'ingegnere", "el / la ingeniero/a"], ["disegnare", "diseñar, dibujar"],
     ["da giovane", "de joven"], ["fondare", "fundar"], ["il cavallino rampante", "el caballito rampante"],
     ["lo sfondo giallo", "el fondo amarillo"], ["il meccanico", "mecánico"], ["mio padre / mia madre", "mi padre / mi madre"],
     ["il trattore", "tractor"]],
    ["¿Dónde trabaja Luca y qué hace? ¿Y Chiara?", "¿Por qué el fondo del escudo de Ferrari es amarillo?",
     "Decí tu trabajo con las dos formas: <i>Faccio...</i> / <i>Sono...</i>"],
    "a esta zona de Emilia-Romagna la llaman <b>Motor Valley</b>: ahí están Ferrari (Maranello), Lamborghini "
    "(Sant'Agata Bolognese), Maserati (Modena) y Ducati (Borgo Panigale, Bologna). "
    "Lamborghini fabricaba tractores antes de hacer autos deportivos."),

7: lettura("I trulli di Alberobello",
    ["Siamo in Puglia, nel sud dell'Italia: il \"tacco\" dello stivale. Ad Alberobello ci sono case molto speciali: i trulli. "
     "I trulli sono case bianche, di pietra, con il tetto a cono. Sul tetto spesso ci sono simboli dipinti.",
     "Io e Giulia abitiamo a Bari, ma lavoriamo ad Alberobello: facciamo i camerieri in un ristorante dentro un trullo. "
     "Ogni giorno i turisti arrivano da tutto il mondo: amano i trulli, fanno molte foto e mangiano le orecchiette, la pasta tipica della Puglia.",
     dialogo([("Turista", "Scusate, voi abitate in un trullo?"), ("Giulia", "No, abitiamo a Bari, in un appartamento. Ma lavoriamo qui!"),
              ("Turista", "E i trulli sono antichi?"), ("Giulia", "Sì, molti trulli hanno più di duecento anni."),
              ("Turista", "E voi siete di Alberobello?"), ("Giulia", "No, siamo di Lecce. E voi, di dove siete?"),
              ("Turista", "Siamo argentini, di Córdoba. Abitiamo in una casa normale... senza tetto a cono!")]),
     "La Puglia non ha solo i trulli: ha il mare, Lecce con le sue chiese barocche e Polignano a Mare, "
     "la città di Domenico Modugno, il cantante di <i>Volare</i>."],
    [["il tacco dello stivale", "el taco de la bota"], ["ci sono", "hay (plural)"], ["la casa / le case", "casa / casas"],
     ["la pietra", "piedra"], ["il tetto a cono", "techo en forma de cono"], ["dipinto", "pintado"],
     ["dentro", "adentro de"], ["da tutto il mondo", "de todo el mundo"], ["Scusate", "Disculpen (a varios)"],
     ["senza", "sin"], ["la chiesa", "iglesia"]],
    ["¿En qué región está Alberobello y cómo son los trulli?", "¿Dónde viven y dónde trabajan Giulia y su compañero?",
     "Buscá en el texto todos los verbos en plural (noi, voi, loro) y escribí su infinitivo."],
    "los trulli de Alberobello son Patrimonio de la Humanidad de la UNESCO desde 1996. "
    "Se construían en piedra seca, sin argamasa."),
}

LETTURE[8] = lettura("In segreteria, a Firenze",
    [esc("Una scuola di lingue vicino a Piazza della Signoria. Un ragazzo argentino entra in segreteria."),
     dialogo([("Segretaria", "Buongiorno! Che cosa Le posso servire?"),
              ("Martín", "Buongiorno. Vorrei iscrivermi a un corso di italiano."),
              ("Segretaria", "Benissimo. Allora facciamo l'iscrizione. Come si chiama?"),
              ("Martín", "Martín Pereyra. Pi – e – erre – e – ipsilon – erre – a."),
              ("Segretaria", "Con la ipsilon! Di dov'è?"),
              ("Martín", "Sono argentino, di Córdoba. Ma adesso abito a Firenze."),
              ("Segretaria", "E qual è il Suo indirizzo?"),
              ("Martín", "Abito in viale dei Mille, numero 21. Il CAP è 50131."),
              ("Segretaria", "Qual è il Suo numero di telefono?"),
              ("Martín", "Tre – quattro – sette, otto – uno – cinque – quattro – otto – sette – uno."),
              ("Segretaria", "E la Sua mail?"),
              ("Martín", "martin punto pereyra chiocciola gmail punto com."),
              ("Segretaria", "Perfetto. Quanti anni ha? E che lavoro fa?"),
              ("Martín", "Ho venticinque anni. Sono ingegnere: lavoro in una fabbrica a Prato."),
              ("Segretaria", "E perché fa questo corso?"),
              ("Martín", "Perché lavoro con colleghi italiani... e perché amo l'Italia!"),
              ("Segretaria", "Bravo! Il corso è il lunedì e il mercoledì, in aula tre. Benvenuto!")]),
     esc("Dopo la lezione, Martín parla con una compagna di corso."),
     dialogo([("Lucía", "Ciao! Anche tu sei argentino?"), ("Martín", "Sì, di Córdoba. E tu?"),
              ("Lucía", "Io sono uruguaiana, di Montevideo. Dove abiti?"),
              ("Martín", "In viale dei Mille. E tu?"), ("Lucía", "Io abito in Corso Italia, vicino al Duomo."),
              ("Martín", "Qual è il tuo numero? Così studiamo insieme!"), ("Lucía", "Certo! Tre – tre – tre...")]),
     "A Firenze, come in tutte le città italiane, ci sono vie, viali, corsi e piazze. La piazza è il cuore della città: "
     "è il posto dove la gente parla, mangia un gelato e guarda la vita che passa."],
    [["la segreteria", "secretaría, administración"], ["Benissimo", "muy bien"], ["l'iscrizione", "inscripción"],
     ["adesso", "ahora"], ["il collega", "colega, compañero de trabajo"], ["il lunedì / il mercoledì", "los lunes / los miércoles"],
     ["l'aula", "aula"], ["Benvenuto!", "¡Bienvenido!"], ["la compagna di corso", "compañera de curso"],
     ["Così studiamo insieme", "Así estudiamos juntos"], ["il cuore", "corazón"], ["la gente", "la gente"]],
    ["¿Qué palabras muestran que la secretaria y Martín hablan de <i>Lei</i>? ¿Y que Martín y Lucía se tutean?",
     "Escribí los datos de Martín como si fuera su <i>biglietto da visita</i>.",
     "¿Por qué Martín dice <i>a Firenze</i> pero <i>in viale dei Mille</i>?"],
    "en Italia casi todos los centros históricos se organizan alrededor de una <i>piazza</i>. "
    "En la Piazza del Campo de Siena se corre el Palio, una carrera de caballos que se hace dos veces por año, en julio y en agosto.")

LETTURE[9] = lettura("Un caffè al Gambrinus, a Napoli",
    [esc("Napoli, Piazza Trieste e Trento. Il Gran Caffè Gambrinus è uno dei bar più famosi d'Italia: è del 1860. "
         "Sono le otto di mattina. Paolo e Camilla entrano al bar."),
     dialogo([("Barista", "Buongiorno, ragazzi! Che cosa prendete?"),
              ("Camilla", "Buongiorno! Per me un cappuccino e un cornetto alla crema, per favore."),
              ("Paolo", "Io prendo un caffè. Un espresso, naturalmente!"),
              ("Camilla", "Ma come? Un caffè e basta? Non mangi niente?"),
              ("Paolo", "No, a colazione bevo solo un caffè. E poi... un altro caffè alle undici!"),
              ("Barista", "Ecco il cappuccino, il cornetto e il caffè. E due bicchieri d'acqua."),
              ("Camilla", "Grazie mille! Mmm... il cornetto è buonissimo."),
              ("Paolo", "Scusi, quant'è?"),
              ("Barista", "Dunque... un caffè, un cappuccino e un cornetto: quattro euro e sessanta."),
              ("Camilla", "Aspetta, Paolo, offro io!"),
              ("Paolo", "Ma no! Oggi offro io, domani offri tu. E... un caffè sospeso, per favore."),
              ("Barista", "Bravo! Allora cinque euro e ottanta."),
              ("Camilla", "Un caffè sospeso? Che cos'è?"),
              ("Paolo", "È una tradizione di Napoli: pago due caffè, ma bevo solo un caffè. "
                        "L'altro caffè è per una persona che non ha soldi.")]),
     "In Italia il bar è il posto della colazione. Gli italiani bevono il caffè in piedi, al banco, in due minuti, "
     "e parlano con il barista come con un amico. E il cappuccino? Solo la mattina: dopo pranzo, mai!"],
    [["naturalmente", "obviamente"], ["e basta", "y nada más"], ["non mangi niente", "no comés nada"],
     ["un altro caffè", "otro café"], ["alle undici", "a las once"], ["buonissimo", "buenísimo"],
     ["Aspetta!", "¡Esperá!"], ["oggi / domani", "hoy / mañana"], ["sospeso", "suspendido, \"en espera\""],
     ["i soldi", "la plata, el dinero"], ["in piedi, al banco", "parado, en la barra"],
     ["dopo pranzo, mai", "después del almuerzo, nunca"]],
    ["¿Qué pide cada uno? ¿Por qué Paolo no come nada?",
     "¿Cuánto pagan antes y después del <i>caffè sospeso</i>? Escribilo con números y en letras.",
     "Buscá en el texto tres sustantivos en plural y escribí su singular."],
    "el <b>caffè sospeso</b> nació en Nápoles: dejás pago un café para alguien que no puede pagarlo, "
    "y el próximo que lo pide lo toma gratis. Y en Italia pedir un <i>cappuccino</i> después de comer "
    "(sobre todo con la cena) es la forma más rápida de que te reconozcan como turista.")

LETTURE[10] = lettura("Una giornata a tavola con la famiglia Rossi",
    [esc("Bologna. La famiglia Rossi: Marco (il papà), Giulia (la mamma) e i figli Luca e Sara."),
     "La mattina, alle sette, la famiglia Rossi fa colazione insieme. Marco beve solo un caffè: non mangia a colazione. "
     "Invece Luca mangia molto: latte con i cereali, pane, burro e marmellata. Anche Sara ama una colazione abbondante: "
     "yogurt, frutta fresca e biscotti. Giulia prende un cappuccino e un cornetto al bar, vicino all'ufficio.",
     "A pranzo, all'una, Marco e Giulia mangiano al lavoro: un panino con prosciutto cotto o un'insalata mista. "
     "I ragazzi invece pranzano a scuola: pasta al pomodoro, pesce o pollo, e frutta.",
     "Alle quattro c'è la merenda: per Luca e Sara pane e cioccolata, o un gelato. ",
     "La sera, alle otto, la famiglia cena a casa. Giulia è vegetariana: non mangia carne e non mangia pesce. "
     "Anche Sara non mangia carne. Marco invece ama la carne: stasera mangia una bistecca con le patate. "
     "Da bere? Acqua naturale per i ragazzi, un bicchiere di vino rosso per Marco e vino bianco per Giulia.",
     dialogo([("Luca", "Mamma, che cosa mangiamo domenica?"),
              ("Giulia", "Domenica pranziamo dalla nonna: tortellini, come sempre!"),
              ("Sara", "Evviva! I tortellini della nonna sono buonissimi."),
              ("Marco", "E io porto il formaggio: un parmigiano stagionato trenta mesi!")])],
    [["insieme", "juntos"], ["la marmellata", "mermelada"], ["abbondante", "abundante"], ["al lavoro", "en el trabajo"],
     ["la merenda", "la merienda"], ["la cioccolata", "chocolate"], ["stasera", "esta noche"],
     ["dalla nonna", "en lo de la abuela"], ["Evviva!", "¡Viva! ¡Bien!"], ["portare", "llevar, traer"],
     ["stagionato trenta mesi", "estacionado (madurado) treinta meses"]],
    ["¿Quién no come nada en el desayuno? ¿Quién come mucho?",
     "Buscá en el texto todas las frases con <i>anche</i> y con <i>invece</i>. ¿Qué indica cada una?",
     "¿A qué hora son <i>colazione, pranzo, merenda</i> y <i>cena</i>? ¿Coinciden con los horarios argentinos?"],
    "los <b>tortellini</b> son típicos de Bologna y Modena, y la tradición es comerlos <i>in brodo</i> (en caldo), "
    "sobre todo en Navidad. Y en Italia se cena más temprano que en Argentina: entre las 19:30 y las 21.")

LETTURE[11] = lettura("Alla Trattoria da Maria",
    [esc("Roma, Trastevere. Sabato sera. Martín e Lucía entrano in una trattoria."),
     dialogo([("Cameriera", "Buonasera! Ecco il menù. Intanto volete ordinare qualcosa da bere?"),
              ("Lucía", "Sì, grazie. Una bottiglia d'acqua naturale."),
              ("Martín", "E per me una birra, per favore."),
              ("Cameriera", "Benissimo. Volete un antipasto?"),
              ("Martín", "Per antipasto io prendo gli affettati: il prosciutto e il salame."),
              ("Lucía", "Per me invece una bruschetta al pomodoro."),
              ("Cameriera", "E per primo?"),
              ("Martín", "Io prendo gli spaghetti alla carbonara. Sono di Roma, no?"),
              ("Cameriera", "Sì, sono il piatto tipico di Roma! E Lei, signora?"),
              ("Lucía", "Io non voglio il primo. Avete un piatto del giorno?"),
              ("Cameriera", "Sì, la frittura di pesce. Oppure può prendere la parmigiana di melanzane."),
              ("Lucía", "Allora la parmigiana, grazie. Sono vegetariana."),
              ("Cameriera", "Vuole anche un contorno? Abbiamo l'insalata mista, le patate fritte..."),
              ("Lucía", "Un'insalata mista, per favore."),
              ("Cameriera", "E Lei, signore, non prende il secondo?"),
              ("Martín", "No, per adesso va bene così. Ma dopo vogliamo il dolce: possiamo avere due tiramisù?"),
              ("Cameriera", "Certo! I tiramisù della nonna Maria sono famosi.")]),
     esc("Alla fine della cena."),
     dialogo([("Martín", "Scusi, il conto, per favore."),
              ("Cameriera", "Ecco. Pagate in contanti o con la carta?"),
              ("Lucía", "Con la carta. Grazie, è tutto buonissimo!"),
              ("Cameriera", "Grazie a voi! Buonanotte e... in bocca al lupo per l'esame di italiano!"),
              ("Martín e Lucía", "Crepi!")])],
    [["intanto", "mientras tanto"], ["la bottiglia", "botella"], ["gli affettati", "fiambres"],
     ["il piatto tipico", "plato típico"], ["la frittura di pesce", "fritura de pescado"],
     ["la parmigiana di melanzane", "berenjenas a la parmesana"], ["per adesso", "por ahora"],
     ["dopo", "después"], ["il conto", "la cuenta"], ["in contanti / con la carta", "en efectivo / con tarjeta"],
     ["l'esame", "el examen"]],
    ["¿Qué pide cada uno de antipasto, primo y contorno? ¿Quién no pide el segundo?",
     "Buscá todos los verbos <i>volere</i> y <i>potere</i> del diálogo y decí a qué persona corresponden.",
     "Buscá los sustantivos en plural con su artículo (<i>gli affettati, le patate...</i>) y escribí el singular."],
    "la <b>carbonara</b> romana tradicional se hace con <i>guanciale</i> (cachete de cerdo curado), <i>pecorino romano</i>, "
    "huevo y pimienta: <b>sin crema</b>. Ponerle crema es, para un romano, casi una ofensa.")

LETTURE[12] = lettura("Una prenotazione per due",
    [esc("Giovedì mattina. Martín telefona a un ristorante di Bologna."),
     dialogo([("Cameriere", "Pronto? Ristorante Da Gino."),
              ("Martín", "Pronto, buongiorno. Vorrei prenotare un tavolo per due persone."),
              ("Cameriere", "Per quando?"),
              ("Martín", "Per sabato sera, alle nove."),
              ("Cameriere", "Alle nove... sì, va bene. A che nome?"),
              ("Martín", "Pereyra. Pi – e – erre – e – ipsilon – erre – a."),
              ("Cameriere", "Perfetto, signor Pereyra. A sabato, allora!"),
              ("Martín", "Grazie, arrivederci!")]),
     esc("Sabato sera, al ristorante."),
     dialogo([("Martín", "Buonasera, abbiamo una prenotazione per due persone. Pereyra."),
              ("Cameriere", "Pereyra, sì. Prego, signori. Va bene questo tavolo?"),
              ("Lucía", "Va benissimo, grazie. Per favore, possiamo avere il menù?"),
              ("Cameriere", "Prego, ecco il menù. Da bere?"),
              ("Martín", "Un calice di vino rosso per me e una bottiglia d'acqua frizzante."),
              ("Lucía", "Io prendo le tagliatelle al ragù. E tu?"),
              ("Martín", "Io vorrei i tortellini in brodo e poi la cotoletta alla bolognese."),
              ("Cameriere", "Ottima scelta! E come antipasto? Abbiamo un tagliere di salumi: prosciutto, mortadella, coppa..."),
              ("Lucía", "La coppa? Che cos'è?"),
              ("Cameriere", "È un salume fatto con il collo del maiale, signora. In Argentina si chiama... bondiola, no?"),
              ("Martín", "Esatto! Allora il tagliere, per favore.")]),
     esc("Alla fine della cena."),
     dialogo([("Martín", "Il conto, per favore."),
              ("Cameriere", "Subito, signore."),
              ("Martín", "Posso pagare con la carta?"),
              ("Cameriere", "Certo! Bancomat o carta di credito?"),
              ("Martín", "Bancomat. E il caffè? Al bar sotto casa: lì paghiamo alla cassa, con lo scontrino!")])],
    [["prenotare un tavolo", "reservar una mesa"], ["A che nome?", "¿A nombre de quién?"], ["A sabato!", "¡Hasta el sábado!"],
     ["il calice", "copa (de vino)"], ["le tagliatelle al ragù", "tallarines con salsa boloñesa"],
     ["la cotoletta", "milanesa"], ["Ottima scelta!", "¡Excelente elección!"], ["il tagliere di salumi", "tabla de fiambres"],
     ["il collo del maiale", "el cuello del cerdo"], ["Subito", "Enseguida"], ["sotto casa", "abajo de casa, a la vuelta"]],
    ["¿Para cuándo y para cuántas personas reserva Martín?",
     "Buscá todos los <i>prego</i>, <i>per favore</i> y <i>vorrei</i>. ¿Para qué se usa cada uno?",
     "¿Cómo paga Martín en el restaurante? ¿Y cómo se paga en el bar?"],
    "la <b>cotoletta alla bolognese</b> es una milanesa cubierta con jamón y parmesano gratinados. "
    "Y en muchos restaurantes italianos la cuenta trae el <b>coperto</b>: un cargo fijo por persona por el pan y el servicio de mesa.")

LETTURE[13] = lettura("Cerco casa a Napoli",
    [esc("Napoli. Sara ha 27 anni, è insegnante e cerca un appartamento. Oggi visita due case con un'agente immobiliare."),
     dialogo([("Agente", "Buongiorno, Sara! Ecco il primo appartamento: è in centro, in un palazzo antico."),
              ("Sara", "Che bello! Ma è grande?"),
              ("Agente", "Non molto: ha due stanze, una cucina piccola e un bagno. Ma ha un terrazzo con vista sul Vesuvio!"),
              ("Sara", "Bellissimo! E il quartiere?"),
              ("Agente", "È un quartiere vivo, con bar, ristoranti, negozi... ma è un po' rumoroso."),
              ("Sara", "Io dormo male con il rumore. E quanto costa?"),
              ("Agente", "Novecento euro al mese."),
              ("Sara", "Mamma mia, è caro!")]),
     esc("Il pomeriggio, il secondo appartamento."),
     dialogo([("Agente", "Questo appartamento invece è in periferia, in una villetta con giardino."),
              ("Sara", "È nuovo?"),
              ("Agente", "Sì, nuovo e silenzioso. Ha il soggiorno, la camera da letto, lo studio, la cucina e due bagni. E c'è anche il garage."),
              ("Sara", "E il prezzo?"),
              ("Agente", "Seicento euro: è economico."),
              ("Sara", "Perfetto! Ma il centro è lontano... Io lavoro in centro e non ho la macchina."),
              ("Agente", "C'è la metropolitana a cinque minuti."),
              ("Sara", "Allora... preferisco la villetta! Ho anche un posto per le mie piante.")]),
     "A Napoli molte persone abitano nei palazzi del centro storico, con i balconi pieni di piante e i panni stesi. "
     "In periferia invece ci sono più villette e più spazio, ma servono la macchina o i mezzi pubblici."],
    [["l'agente immobiliare", "agente inmobiliario"], ["il palazzo", "edificio (no \"palacio\")"],
     ["la vista sul Vesuvio", "vista al Vesubio"], ["vivo", "con mucha vida"], ["il rumore", "el ruido"],
     ["al mese", "por mes"], ["Mamma mia!", "¡Madre mía!"], ["il giardino", "jardín, patio"],
     ["lontano", "lejos"], ["la metropolitana", "subte"], ["preferisco", "prefiero (preferire)"],
     ["i panni stesi", "la ropa tendida"]],
    ["¿Qué ventajas y desventajas tiene cada departamento? Hacé una tabla como la del ej. 1b.",
     "Buscá todos los adjetivos y escribí su contrario (<i>rumoroso → silenzioso</i>...).",
     "¿Cuál elegirías vos? Respondé en italiano: <i>Preferisco... perché...</i>"],
    "<b>palazzo</b> no es un palacio: es cualquier edificio de departamentos. Y el apellido <b>Esposito</b>, el más común de Nápoles, "
    "viene de <i>esposto</i> (\"expuesto\"): así se anotaba a los chicos abandonados en los orfanatos.")


def da_leggere(titulo, sottotitolo, parrafos, glosario, nota_txt=None):
    from reportlab.platypus import PageBreak
    s = [PageBreak(), sec("Da leggere"), h2(titulo), info(sottotitolo)]
    for par in parrafos:
        s.append(p(par))
    filas = [["Parola", "Significado", "Parola", "Significado"]]
    for i in range(0, len(glosario), 2):
        a = glosario[i]; b = glosario[i + 1] if i + 1 < len(glosario) else ["", ""]
        filas.append(a + b)
    s += tabla(filas, [38, 47, 38, 47])
    if nota_txt:
        s += nota(nota_txt)
    return s


DA_LEGGERE = {
13: da_leggere("Venezia: una città costruita sull'acqua",
    "Breve articolo di ingegneria e storia · nivel: un poco más alto que la clase, con glosario",
    ["Venezia è una città unica al mondo: non ha strade per le macchine, ma canali. I palazzi, le chiese e le case "
     "sono costruiti su più di cento piccole isole, in una laguna. Ma il terreno della laguna non è solido: è fango, "
     "sabbia e argilla. Come è possibile costruire una città così?",
     "La risposta è sotto l'acqua. I veneziani costruiscono le fondamenta con milioni di <b>pali di legno</b>. "
     "I pali sono di quercia, di larice o di ontano, e sono lunghi da due a quattro metri. Gli operai li battono nel fango, "
     "uno vicino all'altro, fino allo strato di argilla compatta, il <i>caranto</i>. Sopra i pali mettono una piattaforma "
     "di legno, e sopra la piattaforma la pietra d'Istria, una pietra bianca che non assorbe l'acqua. Solo dopo arrivano i mattoni "
     "e il palazzo.",
     "Ma il legno nell'acqua non marcisce? Normalmente sì. Però a Venezia i pali sono sempre sotto il fango, senza ossigeno: "
     "i batteri non possono vivere e il legno non si decompone. Anzi, con i secoli i minerali dell'acqua entrano nel legno "
     "e il palo diventa duro, quasi come una pietra. Per esempio, sotto la basilica della Salute ci sono più di un milione di pali, "
     "e sono lì dal 1631.",
     "Per un ingegnere, Venezia è un grande esempio di <b>fondazione su pali</b>: il peso dell'edificio non va sul fango morbido, "
     "ma scende lungo i pali fino a uno strato più resistente. Una parte del carico va anche nell'attrito tra il palo e il terreno. "
     "È lo stesso principio che oggi usiamo, con il cemento armato, per costruire ponti e grattacieli.",
     "Oggi il problema di Venezia è un altro: l'<b>acqua alta</b>. In inverno, con il vento e la luna, il mare entra nella laguna "
     "e Piazza San Marco va sotto l'acqua. Per questo c'è il MOSE: 78 paratoie mobili, grandi porte di acciaio sul fondo del mare. "
     "Normalmente sono piene d'acqua e restano giù. Quando arriva l'acqua alta, gli ingegneri pompano aria dentro le paratoie: "
     "diventano leggere, si alzano e chiudono la laguna. Dal 2020 il MOSE protegge la città. È un'opera molto costosa e molto discussa, "
     "ma funziona.",
     "Così Venezia è sempre una città speciale: una casa sull'acqua, appoggiata su una foresta capovolta."],
    [["il fango · la sabbia · l'argilla", "barro · arena · arcilla"], ["le fondamenta", "los cimientos"],
     ["il palo di legno", "pilote de madera"], ["la quercia · il larice · l'ontano", "roble · alerce · aliso"],
     ["battere", "golpear, hincar"], ["il mattone", "ladrillo"], ["marcire", "pudrirse"], ["anzi", "al contrario, es más"],
     ["il carico · l'attrito", "la carga · el rozamiento"], ["il cemento armato", "hormigón armado"],
     ["il grattacielo", "rascacielos"], ["la paratoia", "compuerta"], ["pompare", "bombear"],
     ["leggero", "liviano"], ["una foresta capovolta", "un bosque dado vuelta"]],
    "es la idea de un pilote que trabaja <b>por punta</b> (apoya en el <i>caranto</i>) y <b>por fuste</b> (rozamiento lateral). "
    "MOSE = <i>MOdulo Sperimentale Elettromeccanico</i>, y también hace referencia a Moisés, que abrió las aguas."),
}
