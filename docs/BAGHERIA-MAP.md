# MAFIA – TERRA DI BAGHERIA

## Obiettivo

Mantenere il gioco originale di Palermo Drive (motore Three.js, guida, veicoli,
garage, interfaccia, missioni, traffico, audio, salvataggi e multiplayer) e
sostituire il mondo geografico di Palermo con un mondo basato su Bagheria e
sul territorio richiesto: Aspra, Sant'Elia, Santa Flavia e Porticello.

Questa è una conversione della mappa, non una riscrittura del gioco.

## Regole di progetto

- Non modificare o rimuovere i sistemi di gameplay salvo gli adattamenti
  strettamente necessari per coordinate, confini, punti di partenza e luoghi.
- Conservare il motore di streaming a tile da 500 metri e il formato dati
  previsto da `docs/TILES.md`.
- Mantenere una proiezione locale coerente in tutti gli strumenti di bake e
  nel runtime: `tools/bake.py`, `tools/tiles.py`, `src/core/core.js`,
  manifest e dati di gioco.
- Ricavare i confini da dati geografici verificabili (OpenStreetMap e fonti
  territoriali aperte), non da coordinate inventate.
- Rispettare le licenze: codice MIT; dati OpenStreetMap ODbL con attribuzione;
  modelli, musiche e altri asset mantengono le rispettive licenze.
- Non pubblicare la nuova mappa come completa finché tile, terreno, costa,
  minimappa, punti di partenza e test di guida non sono stati verificati.

## Ambito geografico

Il mondo deve comprendere Bagheria, Aspra, Sant'Elia, Santa Flavia e Porticello,
con le strade di collegamento necessarie a formare un'unica area esplorabile.
Il perimetro di estrazione dovrà coprire i confini amministrativi OpenStreetMap
di Bagheria (relazione 39531) e Santa Flavia (relazione 39491), includendo Aspra,
Sant'Elia e Porticello. È stato aggiunto in `tools/bagheria_config.py` un
bounding box iniziale provvisorio e un'origine locale centrata su Bagheria.
Prima del bake il rettangolo va ricalcolato sulle geometrie effettive delle
relazioni e ampliato solo quanto serve per le strade di collegamento.

## Sequenza di conversione

1. Definire il bounding box geografico e il punto origine della proiezione.
2. Aggiornare l'estrazione OSM e il bake per produrre edifici, strade, aree,
   arredo urbano e costa del nuovo territorio.
3. Generare terreno e quote usando fonti altimetriche aperte disponibili per
   l'area, senza riutilizzare il terreno di Palermo.
4. Generare manifest e tile da 500 m, verificando continuità ai bordi.
5. Adattare minimappa, mappa di selezione, spawn e luoghi nominati.
6. Sostituire i riferimenti geografici specifici di Palermo nei punti di
   gameplay (missioni, gare, fermate, landmark e percorsi), preservando i
   relativi sistemi.
7. Eseguire controlli di caricamento, collisioni, traffico, navigazione,
   prestazioni e salvataggio prima della pubblicazione.

## Stato iniziale

- [x] Fork indipendente del repository originale.
- [x] Branch di lavoro `bagheria-map`.
- [x] Piano di conversione documentato.
- [x] Individuate le relazioni OSM dei due comuni: Bagheria 39531 e Santa Flavia 39491.
- [x] Aggiunta configurazione geografica iniziale per i tool di bake.
- [ ] Scaricare e verificare le geometrie delle relazioni; rendere definitivo il bounding box.
- [ ] Nuovi dati OSM e terreno (non ancora scaricati né generati).
- [ ] Nuovi tile e manifest.
- [ ] Minimap, spawn e luoghi adattati.
- [ ] Test di gioco e pubblicazione.

## Nota

I file originali di Palermo restano intatti su `main`. Tutto il lavoro di
conversione viene sviluppato nel branch `bagheria-map`.
