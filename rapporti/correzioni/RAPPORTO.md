# Controllo dei canali

Riepilogo: CORRETTO 4, CORRETTO IN PARTE 4, ROTTO 6, DOMINIO PARCHEGGIATO 3, BLOCCO ANTI BOT 1, IRRAGGIUNGIBILE 9, CLOUDFLARE 1, NON VERIFICATO 5, OK 18, SENZA INDIRIZZO 6, TEMPO SCADUTO 1

## CORRETTO (4)

### casacinema
Sito: https://casa-cinema.best
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- il sito reindirizza a un altro indirizzo: https://casa-cinema.work (in channels.json c'e https://casa-cinema.best)
- ROTTO: peliculas /film | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/casacinema/pagina_peliculas_film.html
-   regex proposta: 47 titoli su 48 card | gruppi persi: quality1
-   gruppi non piu presenti nelle card e non essenziali per S4Me: quality1
- ROTTO: peliculas /serie-tv | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/casacinema/pagina_peliculas_serie_tv.html
-   regex proposta: 48 titoli su 47 card | gruppi persi: quality1
-   gruppi non piu presenti nelle card e non essenziali per S4Me: quality1
- ROTTO: peliculas /miniserie-tv | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/casacinema/pagina_peliculas_miniserie_tv.html
-   regex proposta: 48 titoli su 47 card | gruppi persi: quality1
-   gruppi non piu presenti nelle card e non essenziali per S4Me: quality1
- file corretto scritto in rapporti/correzioni/casacinema: 3 pagine su 3 ora trovano titoli
- riga per channels.json: "casacinema": "https://casa-cinema.work",

### dinostreaming
Sito: https://dinostreaming.it
- ROTTO: peliculas /film-category/al-cinema/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/dinostreaming/pagina_peliculas_film_category_al_cinema.html
-   dati incorporati nella pagina: 5 elementi (campi: titolo, link)
-   peliculas: riscritta dai dati incorporati
- file corretto scritto in rapporti/correzioni/dinostreaming: 1 pagine su 1 ora trovano titoli

### guardaseriecam
Sito: https://guardaseriex.bid
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- il sito reindirizza a un altro indirizzo: https://guardaseriex.my (in channels.json c'e https://guardaseriex.bid)
- ROTTO: peliculas /serietv-streaming | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/guardaseriecam/pagina_peliculas_serietv_streaming.html
-   dati incorporati nella pagina: 60 elementi (campi: titolo, link, immagine)
-   la regex sul codice html (60 card) e peggiore: scelgo i dati incorporati
-   peliculas: riscritta dai dati incorporati
- file corretto scritto in rapporti/correzioni/guardaseriecam: 1 pagine su 1 ora trovano titoli
- riga per channels.json: "guardaseriecam": "https://guardaseriex.my",

### guardaserieicu
Sito: https://guardaseriex.cyou
- indirizzo scritto nel canale: https://guardaseriex.cyou
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- il sito reindirizza a un altro indirizzo: https://guardaseriex.my (in channels.json c'e https://guardaseriex.cyou)
- ROTTO: peliculas /serietv-streaming/page/1/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/guardaserieicu/pagina_peliculas_serietv_streaming_page_1.html
-   dati incorporati nella pagina: 60 elementi (campi: titolo, link, immagine)
-   la regex sul codice html (60 card) e peggiore: scelgo i dati incorporati
-   peliculas: riscritta dai dati incorporati
- file corretto scritto in rapporti/correzioni/guardaserieicu: 1 pagine su 1 ora trovano titoli
- riga per channels.json: "guardaserieicu": "https://guardaseriex.my",

## CORRETTO IN PARTE (4)

### altadefinizione01
Sito: https://altadefinizione-01.ws
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- il sito reindirizza a un altro indirizzo: https://altadefinizione-01.club (in channels.json c'e https://altadefinizione-01.ws)
- ROTTO: peliculas /lastnews/ | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/altadefinizione01/pagina_peliculas_lastnews.html
-   dati incorporati nella pagina: 48 elementi (campi: titolo, link, immagine)
-   la regex sul codice html (47 card) e peggiore: scelgo i dati incorporati
- ROTTO: peliculas /cinema/ | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/altadefinizione01/pagina_peliculas_cinema.html
-   regex proposta: 60 titoli su 59 card | gruppi persi: duration, episode, genre, plot, quality, rating
-   non applicata al file: la funzione ha piu varianti di regex
- ROTTO: peliculas /sub-ita/ | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/altadefinizione01/pagina_peliculas_sub_ita.html
-   dati incorporati nella pagina: 60 elementi (campi: titolo, link, immagine)
-   la regex sul codice html (37 card) e peggiore: scelgo i dati incorporati
-   peliculas: riscritta dai dati incorporati
- file corretto scritto in rapporti/correzioni/altadefinizione01: 2 pagine su 3 ora trovano titoli
- attenzione: non tutte le pagine sono state riparate, il canale resta da rivedere a mano
- riga per channels.json: "altadefinizione01": "https://altadefinizione-01.club",

### cinetecadibologna
Sito: http://cinestore.cinetecadibologna.it
- ROTTO: peliculas /video/alfabetico_completo | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/cinetecadibologna/pagina_peliculas_video_alfabetico_completo.html
-   patronBlock rimosso: senza blocco le regex dei titoli trovano 10 risultati sull'intera pagina (da controllare: potrebbero entrare anche card di slider o barre laterali)
- ROTTO: menu /video/epoche | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/cinetecadibologna/pagina_menu_video_epoche.html
-   regex proposta: 10 titoli su 10 card
-   non applicata al file: la funzione ha piu varianti di regex
- OK: menu /video/registi | 20 risultati
- OK: menu /video/attori | 19 risultati
- file corretto scritto in rapporti/correzioni/cinetecadibologna: 3 pagine su 4 ora trovano titoli
- attenzione: non tutte le pagine sono state riparate, il canale resta da rivedere a mano

### eurostreaming_actor
Sito: https://guardaseriex.bid
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- il sito reindirizza a un altro indirizzo: https://guardaseriex.my (in channels.json c'e https://guardaseriex.bid)
- ROTTO: peliculas /animazione/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/eurostreaming_actor/pagina_peliculas_animazione.html
-   dati incorporati nella pagina: 60 elementi (campi: titolo, link, immagine)
-   la regex sul codice html (60 card) e peggiore: scelgo i dati incorporati
- ROTTO: peliculas /aggiornamento-episodi/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/eurostreaming_actor/pagina_peliculas_aggiornamento_episodi.html
-   nessuna regex sostitutiva trovata automaticamente in /aggiornamento-episodi/
-   peliculas: riscritta dai dati incorporati
- file corretto scritto in rapporti/correzioni/eurostreaming_actor: 1 pagine su 2 ora trovano titoli
- attenzione: non tutte le pagine sono state riparate, il canale resta da rivedere a mano
- riga per channels.json: "eurostreaming_actor": "https://guardaseriex.my",

### ilgeniodellostreaming_cam
Sito: https://il-geniodellostreaming.one
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- il sito reindirizza a un altro indirizzo: https://il-geniodellostreaming.bid (in channels.json c'e https://il-geniodellostreaming.one)
- ROTTO: peliculas /catalog/all | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/ilgeniodellostreaming_cam/pagina_peliculas_catalog_all.html
-   nessuna regex sostitutiva trovata automaticamente in /catalog/all
- ROTTO: peliculas /serie-tv/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/ilgeniodellostreaming_cam/pagina_peliculas_serie_tv.html
-   dati incorporati nella pagina: 48 elementi (campi: titolo, link, immagine)
-   la regex sul codice html (48 card) e peggiore: scelgo i dati incorporati
-   peliculas: riscritta dai dati incorporati
- file corretto scritto in rapporti/correzioni/ilgeniodellostreaming_cam: 1 pagine su 2 ora trovano titoli
- attenzione: non tutte le pagine sono state riparate, il canale resta da rivedere a mano
- riga per channels.json: "ilgeniodellostreaming_cam": "https://il-geniodellostreaming.bid",

## ROTTO (6)

### cineblog001
Sito: https://cine-blog01.one
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- il sito reindirizza a un altro indirizzo: https://cine-blog01.my (in channels.json c'e https://cine-blog01.one)
- ROTTO: peliculas /film/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/cineblog001/pagina_peliculas_film.html
-   regex proposta: 47 titoli su 48 card
-   non applicata al file: regex dinamica
- ROTTO: peliculas /serie-tv/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/cineblog001/pagina_peliculas_serie_tv.html
-   regex proposta: 48 titoli su 47 card
-   non applicata al file: regex dinamica
- ROTTO: peliculas /sub-ita/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/cineblog001/pagina_peliculas_sub_ita.html
-   regex proposta: 17 titoli su 24 card
-   non applicata al file: regex dinamica
- riga per channels.json: "cineblog001": "https://cine-blog01.my",

### dreamsub
Sito: https://www.animeworld.ac
- ROTTO: peliculas /search?typeY=tv | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/dreamsub/pagina_peliculas_search_typeY_tv.html
-   regex proposta: 249 titoli su 228 card | gruppi persi: episode, year
-   non applicata al file: la funzione ha piu varianti di regex
- ROTTO: peliculas /search?typeY=movie | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/dreamsub/pagina_peliculas_search_typeY_movie.html
-   regex proposta: 249 titoli su 228 card | gruppi persi: episode, year
-   non applicata al file: la funzione ha piu varianti di regex
- ROTTO: peliculas /search?typeY=oav | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/dreamsub/pagina_peliculas_search_typeY_oav.html
-   regex proposta: 249 titoli su 228 card | gruppi persi: episode, year
-   non applicata al file: la funzione ha piu varianti di regex
- ROTTO: peliculas /search?typeY=spinoff | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/dreamsub/pagina_peliculas_search_typeY_spinoff.html
-   regex proposta: 249 titoli su 228 card | gruppi persi: episode, year
-   non applicata al file: la funzione ha piu varianti di regex

### italiafilm
Sito: https://italia-film.lifestyle
- ROTTO: list /film/ | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/italiafilm/pagina_list_film.html
-   nessuna regex sostitutiva trovata automaticamente in /film/
- ROTTO: list /cinema/ | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/italiafilm/pagina_list_cinema.html
-   nessuna regex sostitutiva trovata automaticamente in /cinema/
- ROTTO: list /sub-ita/ | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/italiafilm/pagina_list_sub_ita.html
-   nessuna regex sostitutiva trovata automaticamente in /sub-ita/
- ROTTO: list /top-del-mese.html | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/italiafilm/pagina_list_top_del_mese_html.html
-   nessuna regex sostitutiva trovata automaticamente in /top-del-mese.html

### metalvideo
Sito: https://metalvideo.com
- indirizzo scritto nel canale: https://metalvideo.com
- ROTTO: peliculas /videos/latest | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/metalvideo/pagina_peliculas_videos_latest.html
-   nessuna regex sostitutiva trovata automaticamente in /videos/latest
- ROTTO: peliculas /videos/top | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/metalvideo/pagina_peliculas_videos_top.html
-   nessuna regex sostitutiva trovata automaticamente in /videos/top

### streamingcommunity
Sito: https://streamingcommunityz.meme
- home https://streamingcommunityz.meme: FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl
- PROBLEMA: Pagina film (sliders) | /it/movies non trova props.sliders.0.titles FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl
- PROBLEMA: Pagina serie TV (sliders) | /it/tv-shows non trova props.sliders.0.titles FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl
- PROBLEMA: Archivio | /it/archive non trova props.titles FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl
- PROBLEMA: Archivio film | /it/archive?type=movie non trova props.titles FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl
- PROBLEMA: Archivio serie TV | /it/archive?type=tv non trova props.titles FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl
- PROBLEMA: Archivio per nome | /it/archive?sort=name non trova props.titles FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl
- PROBLEMA: Ricerca | /it/search?q=matrix non trova props.titles FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl
- PROBLEMA: Generi | /it/movies non trova props.genres FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl
- PROBLEMA: nessuna serie trovata in /it/archive?type=tv per provare stagioni ed episodi

### tantifilm
Sito: https://tanti-film.blog
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- il sito reindirizza a un altro indirizzo: https://tanti-film.life (in channels.json c'e https://tanti-film.blog)
- ROTTO: peliculas /film | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/tantifilm/pagina_peliculas_film.html
-   regex proposta: 165 titoli su 164 card | gruppi persi: quality
-   non applicata al file: la funzione ha piu varianti di regex
- ROTTO: peliculas /serie-tv/ | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/tantifilm/pagina_peliculas_serie_tv.html
-   regex proposta: 165 titoli su 165 card | gruppi persi: quality, year
-   non applicata al file: la funzione ha piu varianti di regex
- riga per channels.json: "tantifilm": "https://tanti-film.life",

## DOMINIO PARCHEGGIATO (3)

### animealtadefinizione
Sito: https://www.domainname.de
- la home di https://www.domainname.de sembra un dominio in vendita o vuoto | motivo: frase "Domainname.de" | link: 23 | dimensione: 25306 | titolo: Buy & sell domains safely | Domainname.de

### lordchannel
Sito: https://lordchannel.net
- la home di https://lordchannel.net sembra un dominio in vendita o vuoto | motivo: pagina quasi vuota | link: 0 | dimensione: 1938 | titolo: Manutenzione – LC3Remix

### serietvu
Sito: http://ww1.serietvu.live
- la home di http://ww1.serietvu.live sembra un dominio in vendita o vuoto | motivo: frase "abovedomains" | link: 1 | dimensione: 27412 | titolo: nessuno

## BLOCCO ANTI BOT (1)

### cinemalibero
Sito: https://cinemalibero.cafe
- peliculas /category/film/: il sito risponde con una pagina di sfida o di redirect via script (titolo "redirecting...", 1 link, 5638 byte): non e un cambio di struttura
- peliculas /category/serie-tv/: il sito risponde con una pagina di sfida o di redirect via script (titolo "redirecting...", 1 link, 5646 byte): non e un cambio di struttura
- peliculas /category/anime-giapponesi/: il sito risponde con una pagina di sfida o di redirect via script (titolo "redirecting...", 1 link, 5666 byte): non e un cambio di struttura
- peliculas /aggiornamenti-serie-tv/: il sito risponde con una pagina di sfida o di redirect via script (titolo "redirecting...", 1 link, 5659 byte): non e un cambio di struttura

## IRRAGGIUNGIBILE (9)

### altadefinizione
Sito: https://altadefinizione.nuovo.live
- findhost non ha dato un indirizzo partendo da https://altadefinizione.nuovo.live: Invalid URL '': No scheme supplied. Perhaps you meant https://?

### altadefinizionecommunity
Sito: https://altaregistrazione.net
- findhost non ha dato un indirizzo partendo da https://altaregistrazione.net: findhost non restituisce un indirizzo (pagina cambiata?)

### animeforce
Sito: https://www.animeforce.it
- il sito non risponde (tempo scaduto) (https://www.animeforce.it)

### cb01anime
Sito: https://cb01new.one
- il nome del sito non esiste piu (DNS) (https://cb01new.one)

### filmpertutti
Sito: https://filmpertuttiiii.nuovo.live
- findhost non ha dato un indirizzo partendo da https://filmpertuttiiii.nuovo.live: findhost non restituisce un indirizzo (pagina cambiata?)

### filmstreaming
Sito: https://film-streaming-ita.cam
- il nome del sito non esiste piu (DNS) (https://film-streaming-ita.cam)

### ilcorsaronero
Sito: https://ilcorsaronero.link
- il sito non risponde (tempo scaduto) (https://ilcorsaronero.link)

### mondoserietv
Sito: http://ww25.mondoserietv.club
- il nome del sito non esiste piu (DNS) (http://ww25.mondoserietv.club)

### piratestreaming
Sito: https://piratestreaming.design
- il nome del sito non esiste piu (DNS) (https://piratestreaming.design)

## CLOUDFLARE (1)

### eurostreaming
Sito: https://eurostream.buzz
- FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl (https://eurostream.buzz)

## NON VERIFICATO (5)

### animeunity
Sito: https://animeunity.cv
- home https://animeunity.cv: FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl
- non controllabile senza parametri: https://animeunity.cv/archive (FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl)
- nessun indirizzo controllabile senza parametri o accessi: canale a API con login o dati dinamici

### aniplay
Sito: https://aniplay.co
- home https://aniplay.co: il sito non risponde (tempo scaduto)
- non controllabile senza parametri: https://aniplay.co/api/anime/advanced-search (il sito non risponde (tempo scaduto))
- non controllabile senza parametri: https://aniplay.co/api/anime/find-by-char (il sito non risponde (tempo scaduto))
- nessun indirizzo controllabile senza parametri o accessi: canale a API con login o dati dinamici

### paramount
Sito: https://www.mtv.com

### streamingita
Sito: https://streamingita.homes

### vixsrc
Sito: https://vixsrc.to
- home https://vixsrc.to: FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Cloudflare has blocked this request. Probabl
- nessun indirizzo controllabile senza parametri o accessi: canale a API con login o dati dinamici

## OK (18)

### 1337x
Sito: https://1337x.to
- indirizzo scritto nel canale: https://1337x.to
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- OK: peliculas /movie-lib-sort/all/it/popularity/desc/all/1/ | 14 risultati
- OK: peliculas /movie-library/1/ | 25 risultati

### accuradio
Sito: https://www.accuradio.com
- indirizzo scritto nel canale: https://www.accuradio.com
- OK: peliculas / | 48 risultati

### altadefinizioneclick
Sito: https://altadefinizionex.ink
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- il sito reindirizza a un altro indirizzo: https://altadefinizionex.press (in channels.json c'e https://altadefinizionex.ink)
- OK: peliculas /film/ | 30 risultati
- OK: peliculas /serie-tv/ | 30 risultati
- riga per channels.json: "altadefinizioneclick": "https://altadefinizionex.press",

### animesaturn
Sito: https://www.animesaturn.net
- OK: peliculas /az-list | 30 risultati
- OK: peliculas /filter?languages=it | 30 risultati
- OK: peliculas /filter?languages=jp | 30 risultati
- OK: peliculas /filter?sort=best_rated | 30 risultati

### animeworld
Sito: https://www.animeworld.ac
- OK: peliculas /filter?sort= | 40 risultati
- OK: peliculas /ongoing | 40 risultati
- OK: peliculas /updated | 80 risultati
- OK: peliculas /newest | 40 risultati

### bt4g
Sito: https://bt4gprx.com
- OK: peliculas /search?q=matrix&category=movie&page=rss&orderby=seeders | 15 risultati

### discoveryplus
Sito: https://www.discoveryplus.com
- OK: https://eu1-prod-direct.discoveryplus.com | html

### hd4me
Sito: https://hd4me.net
- OK: peliculas /index | 4034 risultati

### justwatch
Sito: https://www.justwatch.com
- OK: https://www.justwatch.com/ | html
- non controllabile senza parametri: https://apis.justwatch.com/graphql (HTTP 400)

### la7
Sito: https://www.la7play.it
- indirizzo scritto nel canale: https://www.la7play.it
- OK: https://www.la7play.it/programmi | html
- OK: https://www.la7play.it/film | html
- OK: https://www.la7play.it/documentari | html
- OK: https://www.la7play.it/tgla7/puntate | html
- OK: https://www.la7play.it/coffee-tech | html
- OK: https://www.la7play.it/ | html
- OK: https://www.la7play.it/dirette/la7-cinema | html
- OK: https://www.la7play.it | html

### mediasetplay
Sito: https://mediasetinfinity.mediaset.it
- OK: https://mediasetinfinity.mediaset.it/cinema | html
- OK: https://mediasetinfinity.mediaset.it/fiction | html
- OK: https://mediasetinfinity.mediaset.it/programmitv | html
- OK: https://mediasetinfinity.mediaset.it/talent | html
- OK: https://mediasetinfinity.mediaset.it/kids | html
- OK: https://mediasetinfinity.mediaset.it/documentari | html
- non controllabile senza parametri: https://api-ott-prod-fe.mediaset.net/PROD/play/reco/anonymous/v2.0? (HTTP 401)
- OK: https://mediasetinfinity.mediaset.it | html
- non controllabile senza parametri: https://api-ott-prod-fe.mediaset.net/PROD/play/idm/anonymous/login/v2.0 (HTTP 403)
- non controllabile senza parametri: https://api-ott-prod-fe.mediaset.net/PROD/play/reco/anonymous/v2.0 (HTTP 401)

### plutotv
Sito: https://pluto.tv
- OK: https://pluto.tv/it/live-tv/ | html
- non controllabile senza parametri: https://api.pluto.tv (HTTP 404)
- non controllabile senza parametri: https://boot.pluto.tv/v4/start (HTTP 400)
- non controllabile senza parametri: https://cfd-v4-service-channel-stitcher-use1-1.prd.pluto.tv (HTTP 404)
- non controllabile senza parametri: https://cfd-v4-service-stitcher-dash-use1-1.prd.pluto.tv (HTTP 404)
- OK: https://pluto.tv | html
- OK: https://pluto.tv/ | html

### raiplay
Sito: https://www.raiplay.it
- attenzione: https://www.raiplay.it/palinsesto/onAir.json | chiavi sparite (non lette dal canale): on_air[].currentItem.parental_control_level, on_air[].nextItem.parental_control_level
- OK: https://www.raiplay.it/dirette | html
- OK: https://www.raiplay.it/guidatv.json | json, struttura invariata
- OK: https://www.raiplay.it/guidatv | html
- OK: https://www.raiplay.it/tipologia/film/index.json | json, struttura invariata
- OK: https://www.raiplay.it/film | html
- OK: https://www.raiplay.it/tipologia/serieitaliane/index.json | json, struttura invariata
- OK: https://www.raiplay.it/serieitaliane | html
- OK: https://www.raiplay.it/tipologia/serieinternazionali/index.json | json, struttura invariata
- OK: https://www.raiplay.it/serieinternazionali | html

### thepiratebay
Sito: https://apibay.org
- OK: https://apibay.org/q.php?q=matrix | json, struttura invariata

### toonitalia
Sito: https://toonitalia.xyz
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- OK: peliculas /category/anime | 400 risultati
- OK: peliculas /anime-ita | 2786 risultati
- attenzione: peliculas /anime-ita, patronNext non trova la pagina successiva (puo essere l'ultima pagina)
- OK: peliculas /contatti | 824 risultati
- attenzione: peliculas /contatti, patronNext non trova la pagina successiva (puo essere l'ultima pagina)

### tunein
Sito: http://api.radiotime.com
- indirizzo scritto nel canale: http://api.radiotime.com
- OK: http://api.radiotime.com | html
- OK: https://opml.radiotime.com/Tune.ashx?render=json&id=s24939 | json, struttura invariata

### videosky
Sito: https://video.sky.it
- indirizzo scritto nel canale: https://video.sky.it
- OK: https://video.sky.it/api/v1/getLivestream?id=7 | json, struttura invariata
- OK: https://video.sky.it/api/v1/getLivestream?id=2 | json, struttura invariata
- OK: https://video.sky.it/api/v1/getLivestream?id=1 | json, struttura invariata
- OK: https://video.sky.it | html
- non controllabile senza parametri: https://video.sky.it/api/v1 (HTTP 404)

### vvvvid
Sito: https://www.vvvvid.it
- indirizzo scritto nel canale: https://www.vvvvid.it
- OK: https://www.vvvvid.it/vvvvid/ondemand/anime/ | html
- OK: https://www.vvvvid.it/vvvvid/ondemand/film/ | html
- OK: https://www.vvvvid.it/vvvvid/ondemand/series/ | html
- OK: https://www.vvvvid.it/vvvvid/ondemand/show/ | html
- OK: https://www.vvvvid.it/vvvvid/ondemand/kids/ | html
- OK: https://www.vvvvid.it/user/login | html
- OK: https://www.vvvvid.it/vvvvid/ondemand/ | html
- OK: https://www.vvvvid.it | html
- non controllabile senza parametri: https://or01.top-ix.org/videomg/_definst_/mp4: (HTTP 404)

## SENZA INDIRIZZO (6)

### animeuniverse
Sito: n.d.
- canale non attivo: non e in channels.json e non ha un indirizzo fisso nel file

### guardaserieclick
Sito: n.d.
- canale non attivo: non e in channels.json e non ha un indirizzo fisso nel file

### ilgeniodellostreaming
Sito: n.d.
- canale non attivo: non e in channels.json e non ha un indirizzo fisso nel file

### italiaserie
Sito: n.d.
- canale non attivo: non e in channels.json e non ha un indirizzo fisso nel file

### streamtime
Sito: n.d.
- canale non attivo: non e in channels.json e non ha un indirizzo fisso nel file

### youtube_channel
Sito: n.d.
- canale non attivo: non e in channels.json e non ha un indirizzo fisso nel file

## TEMPO SCADUTO (1)

### cineblog01
Sito: https://cb01official.uno
- il controllo di questo canale ha superato 600 secondi (sito lento o pagina enorme)

