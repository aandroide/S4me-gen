# S4me-gen

Strumenti per tenere in ordine i canali di S4Me (Stream4me). Non scrive mai nella repo dell'addon: le correzioni pronte stanno in `riparazioni/` e si passano a mano.

## Come e organizzato

| Cartella | Cosa contiene |
|---|---|
| `strumenti/` | Tutti gli script (controllo canali, prova fino al video, generatore, scarica pagine, proxy) e le prove (`strumenti/test/`, con il Kodi finto in `strumenti/test/kodi_finto/`). |
| `canali_base/` | Copia dei canali S4Me ufficiali e `channels.json.txt` con gli indirizzi. Si aggiorna da sola ogni giorno. |
| `riparazioni/` | Canali corretti da me (la7, tantifilm, eurostreaming, streamingcommunity e altri), pronti da portare nell'addon. Le Action li usano al posto dell'originale. |
| `rapporti/` | Risultati delle Action: `correzioni/` (regex rotte e file corretti), `prove/` (esito fino al video), `snapshot_api/` (riferimenti delle API), `pagine/` (pagine scaricate). |
| `archivio/` | Canali generati dal tool e canale di riferimento JustWatch TV. Non servono al controllo giornaliero. |

## Le Action (Actions su GitHub)

- **Controlla canali** (ogni giorno alle 5:23, anche a mano): aggiorna indirizzi e canali da S4Me, prova le regex sui siti veri, scrive `rapporti/correzioni/` e poi prova ogni canale fino al video in `rapporti/prove/`.
- **Controlla canali con Kodi** (ogni giorno, anche a mano): scarica Kodi dal sito ufficiale, lo avvia portable su Windows con S4Me del ramo test e prova menu, pagina successiva, ricerca, TMDB e link di ogni canale. Rapporto in `rapporti/kodi/ultimo.md`, con gli errori nuovi rispetto alla volta prima. Gli script sono in `strumenti/kodi_vero/`. I siti protetti da Cloudflare vengono solo segnalati.
- **Controlla framework** (a ogni modifica di `riparazioni/`, anche a mano): verifica che canali e server seguano le regole di `strumenti/REGOLE_FRAMEWORK.md`. Il generatore aggiunge la stessa verifica nel rapporto di ogni canale che scrive.
- **Prova canale fino al video**: prova uno o piu canali (e una voce di menu) fino al flusso video.
- **Scarica pagine di un sito**: salva html, frame e richieste di rete in `rapporti/pagine/`.
- **Scarica file di un sito**: scarica file o pagine dal runner e li committa in `file_scaricati/` (da cancellare dopo l'uso).
- **Genera canale S4Me** e **Genera canale S4Me (sul mio PC Windows)**: analizzano un sito nuovo e scrivono il canale in `archivio/canali/<sito>/`.

## Siti che cambiano struttura (Next.js, JSON-LD)

Quando una regex sull'html non trova piu titoli, `strumenti/dati_incorporati.py` cerca nella pagina i dati che il sito incorpora (self.__next_f, __NEXT_DATA__, JSON-LD), riconosce la lista di contenuti con titolo, link, immagine, trama e orario e, se i contenuti sono raggruppati (per esempio puntate dentro un giorno), anche il gruppo. In quel caso il canale corretto riceve funzioni nuove al posto di quelle rotte, piu un piccolo lettore dei dati copiato nel file. Se il controllo ripara solo una parte delle pagine lo stato e `CORRETTO IN PARTE`. Lo stesso lettore lo usa anche il generatore (`Modalita scelta: dati`): scrive un canale con programmi, film, puntate con pagina successiva e giorni della guida. Trova anche la ricerca da solo (modulo, icona con campo, pagina dei risultati con i titoli nei dati, oppure richiesta con parametri in base64). Non rifa da solo dirette, token, DRM e riproduzione protetta: quelle parti si scrivono a mano.

## Sul mio PC (indirizzo italiano)

`PROVA_SUL_MIO_PC.bat` scarica il progetto, prova tutti i canali con `strumenti/prova_locale.py` e mette `prove_locali.zip` sul Desktop.

## Limiti

I runner di GitHub hanno un indirizzo americano: i siti che bloccano fuori Italia o usano Cloudflare duro possono dare falsi errori. Il controllo video con DRM e token va provato sul PC.

## Generatore di canali (`strumenti/s4me_gen.py`)

1. Actions, "Genera canale S4Me", Run workflow: scrivi il sito e avvia (`https://www.justwatch.com/it` per i siti che scelgono il paese dall'IP).
2. Dopo qualche minuto in `archivio/canali/<nome del sito>/` trovi il `.py`, il `.json`, il rapporto e la cattura.
3. Controlla sempre il rapporto: le righe TODO vanno completate a mano.

Se il sito e dietro Cloudflare parte FlareSolverr in Docker. In locale: `python3 strumenti/s4me_gen.py SITO --flaresolverr http://localhost:8191`. Se la run si blocca si ferma da sola dopo 20 minuti.

## Riproduzione e confronto con i file scritti a mano

- `strumenti/esplora_dati.py`: legge le richieste del sito (elenchi completi, ricerca, programmi) e completa le liste.
- `strumenti/riproduzione.py`: impara dal sito come si ottiene il video (diretta e on demand, con o senza DRM, token e licenza) e scrive il codice nel canale generato.
- `strumenti/confronta_canali.py` e workflow `confronta-canali.yml`: confrontano un canale generato con quello scritto a mano (pagine e video).
- Workflow `controlla-canali.yml`, job `rigenera`: se un canale e rotto, lo rigenera dal sito e scrive file e rapporto in `rapporti/correzioni/<canale>/`.
