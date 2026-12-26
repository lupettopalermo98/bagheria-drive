# Bagheria – chiese, bar e Piazza Levante

Inventario iniziale dei punti di interesse da trasferire nella mappa di MAFIA – TERRA DI BAGHERIA.
Le coordinate definitive dei singoli POI devono provenire dalle geometrie OpenStreetMap (nodi/aree), non da punti stimati sulla strada. La lista OSM va quindi usata per completare automaticamente tutti gli esercizi e gli edifici religiosi presenti nel perimetro di gioco.

## Chiese e luoghi di culto da includere

### Bagheria
- Chiesa della Natività della Beata Vergine Maria (Chiesa Madre / Madrice), Piazza Matrice.
- Chiesa del SS. Crocifisso e delle Anime Sante del Purgatorio (Anime Sante / Miseremini), Piazza Cirrincione.
- Chiesa del SS. Sepolcro, Piazza SS. Sepolcro.
- Chiesa di Sant'Antonio da Padova, Via del Convento.
- Chiesa di Maria SS. del Carmelo, Via Angiò.
- Chiesa di San Pietro Apostolo, Via Bernardo Mattarella.
- Chiesa di San Giovanni Bosco, Via Dante.
- Chiesa di San Domenico, Via Passo del Carretto.
- Chiesa della Trasfigurazione del Signore, Via Vivaldi / area Via Benvenuto Cellini.
- Chiesa di Maria SS. del Lume, Corso Butera.
- Chiesa di San Pietro (chiesa vecchia), Corso Butera.
- Cappella di Maria SS. della Luce, area Palazzo Favazzi / Corso Butera.
- Cappella del Cuore di Gesù.
- Cappella di Baglio Casaurro, Via Fabio Filzi.
- Oratorio/cappella degli Armuzzi Santi.
- Comunità/luogo di culto dei Gesuiti, area Villa San Cataldo / Via Consolare.
- Confraternita di San Giuseppe, Via Carà.

### Aspra
- Chiesa di Maria SS. Addolorata, Piazza Monsignor Giuseppe Cipolla.

### Santa Flavia e dintorni del territorio di gioco
- Basilica Soluntina di Sant'Anna, Via Consolare, Santa Flavia.
- Aggiungere anche tutte le altre chiese e cappelle individuate nei dati OSM del perimetro Santa Flavia–Porticello–Sant'Elia.

## Bar, pub e locali da rappresentare

Questi sono punti già individuati da fonti pubbliche; non costituiscono ancora l'elenco completo di tutti i bar. La lista completa va ricavata dai POI OSM con tag `amenity=cafe`, `amenity=bar`, `amenity=pub`, `shop=coffee` e categorie equivalenti, verificando duplicati e attività chiuse.

- U Bacio Bar / Bacio Bar, Via Bernardo Mattarella 94.
- ANNI20 Baarìa, Via Bernardo Mattarella 130.
- Master Cafe, Piazza San Sepolcro 16.
- Bitta, Via del Parlatoio 1/10.
- Trivium Risto-Pub 2.0, Via Papa Giovanni XXIII – Piazza Levante.
- Sonia & Ciccio, Via Papa Giovanni XXIII 66 – Piazza Levante.
- L'Elite Ristorante-Pizzeria, Via Papa Giovanni XXIII 49–53 – Piazza Levante.
- Includere inoltre tutti i bar, caffè, gelaterie e pub che risultano nei dati OSM di Bagheria, Aspra, Sant'Elia, Santa Flavia e Porticello.

## Piazza Levante

- Nome: Piazza Levante (anche indicata come Piazza Commerciale Levante).
- Posizione: Via Papa Giovanni XXIII, Bagheria.
- Riferimenti civici delle attività nella piazza: 49–53 e 66.
- Inserire la piazza come area riconoscibile e percorribile, con accessi, marciapiedi, parcheggi e attività commerciali circostanti. Non trattarla soltanto come un'etichetta sulla strada.
- Il pin attualmente presente in `src/main.js` è provvisorio e va sostituito con il poligono/POI OSM preciso in fase di bake.

## Regole di integrazione nel gioco

1. Conservare tutti i sistemi originali del gioco: i POI aggiungono contenuto, non sostituiscono gameplay o interfaccia.
2. Ogni chiesa deve usare la sagoma dell'edificio reale quando disponibile; le chiese principali meritano un landmark dedicato, le cappelle possono essere edifici dettagliati più piccoli.
3. Ogni bar deve essere collocato sull'edificio reale, con insegna e area esterna quando i dati lo consentono.
4. Non inventare coordinate: usare geometrie OSM e fare snapping sulla strada solo per accessi e ingressi.
5. Deduplicare le attività che compaiono con nomi commerciali differenti ma condividono lo stesso indirizzo/POI.

## Fonti di verifica

- Comune di Bagheria, elenco storico delle chiese: https://www.comune.bagheria.pa.it/index.php/it/page/le-chiese-di-bagheria
- Turismo della Diocesi di Palermo, itinerari mariani e chiese di Bagheria: https://turismo.chiesadipalermo.it/itinerari-e-pellegrinaggi-mariani-nellentroterra/
- OpenStreetMap – elenco cartografico delle chiese mappate: https://ogniluogo.com/it/comuni/bagheria/chiese
- Comune di Bagheria, catalogo amministrazione condivisa (Piazza Levante): https://www.comune.bagheria.pa.it/index.php/it/page/amministrazione-condivisa-catalogo
- Sonia & Ciccio, indirizzo Piazza Levante: https://sites.google.com/view/soniaeciccio-piazzalevante/home
- Trivium Risto-Pub 2.0, indirizzo Piazza Levante: https://www.tripadvisor.it/Restaurant_Review-g1050566-d24104357-Reviews-or15-Trivium_Risto_Pub-Bagheria_Province_of_Palermo_Sicily.html
- L'Elite, indirizzo Piazza Levante: https://www.tripadvisor.it/Restaurant_Review-g1050566-d12907803-Reviews-L_Elite_Ristorante_Pizzeria-Bagheria_Province_of_Palermo_Sicily.html
