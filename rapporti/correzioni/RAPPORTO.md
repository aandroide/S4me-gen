# Controllo dei canali

Riepilogo: CORRETTO 4, CORRETTO IN PARTE 2, ROTTO 5, DOMINIO PARCHEGGIATO 3, BLOCCO ANTI BOT 1, IRRAGGIUNGIBILE 12, CLOUDFLARE 3, NON VERIFICATO 6, OK 16, SENZA INDIRIZZO 6

## CORRETTO (4)

### dinostreaming
Sito: https://dinostreaming.it
- ROTTO: peliculas /film-category/al-cinema/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/dinostreaming/pagina_peliculas_film_category_al_cinema.html
-   dati incorporati nella pagina: 5 elementi (campi: titolo, link)
-   peliculas: riscritta dai dati incorporati
- file corretto scritto in rapporti/correzioni/dinostreaming: 1 pagine su 1 ora trovano titoli

### guardaseriecam
Sito: https://guardaseriex.bid
- ROTTO: peliculas /serietv-streaming | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/guardaseriecam/pagina_peliculas_serietv_streaming.html
-   dati incorporati nella pagina: 60 elementi (campi: titolo, link, immagine)
-   la regex sul codice html (60 card) e peggiore: scelgo i dati incorporati
-   peliculas: riscritta dai dati incorporati
- file corretto scritto in rapporti/correzioni/guardaseriecam: 1 pagine su 1 ora trovano titoli

### guardaserieicu
Sito: https://guardaseriex.cyou
- indirizzo scritto nel canale: https://guardaseriex.cyou
- il sito reindirizza a un altro indirizzo: https://guardaseriex.bid (in channels.json c'e https://guardaseriex.cyou)
- ROTTO: peliculas /serietv-streaming/page/1/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/guardaserieicu/pagina_peliculas_serietv_streaming_page_1.html
-   dati incorporati nella pagina: 60 elementi (campi: titolo, link, immagine)
-   la regex sul codice html (60 card) e peggiore: scelgo i dati incorporati
-   peliculas: riscritta dai dati incorporati
- file corretto scritto in rapporti/correzioni/guardaserieicu: 1 pagine su 1 ora trovano titoli
- riga per channels.json: "guardaserieicu": "https://guardaseriex.bid",

### tantifilm
Sito: https://tanti-film.blog
- ROTTO: peliculas /film | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/tantifilm/pagina_peliculas_film.html
-   patronBlock rimosso: senza blocco le regex dei titoli trovano 35 risultati sull'intera pagina (da controllare: potrebbero entrare anche card di slider o barre laterali)
- ROTTO: peliculas /serie-tv/ | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/tantifilm/pagina_peliculas_serie_tv.html
-   patronBlock rimosso: senza blocco le regex dei titoli trovano 25 risultati sull'intera pagina (da controllare: potrebbero entrare anche card di slider o barre laterali)
- file corretto scritto in rapporti/correzioni/tantifilm: 2 pagine su 2 ora trovano titoli

## CORRETTO IN PARTE (2)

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

## ROTTO (5)

### accuradio
Sito: https://www.accuradio.com
- indirizzo scritto nel canale: https://www.accuradio.com
- ROTTO: peliculas / | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/accuradio/pagina_peliculas_home.html
-   nessuna regex sostitutiva trovata automaticamente in /

### cineblog001
Sito: https://cine-blog01.one
- ROTTO: peliculas /film/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/cineblog001/pagina_peliculas_film.html
-   regex proposta: 47 titoli su 47 card
-   non applicata al file: regex dinamica
- ROTTO: peliculas /serie-tv/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/cineblog001/pagina_peliculas_serie_tv.html
-   regex proposta: 48 titoli su 47 card
-   non applicata al file: regex dinamica
- ROTTO: peliculas /sub-ita/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/cineblog001/pagina_peliculas_sub_ita.html
-   nessuna regex sostitutiva trovata automaticamente in /sub-ita/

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
- peliculas /search?typeY=oav: pagina non scaricata (il sito non risponde (tempo scaduto))
- ROTTO: peliculas /search?typeY=spinoff | patronBlock non trova nessun blocco
-   campione della pagina salvato in rapporti/correzioni/dreamsub/pagina_peliculas_search_typeY_spinoff.html
-   regex proposta: 249 titoli su 228 card | gruppi persi: episode, year
-   non applicata al file: la funzione ha piu varianti di regex

### ilgeniodellostreaming_cam
Sito: https://il-geniodellostreaming.one
- OK: peliculas /catalog/all | 19 risultati
- ROTTO: peliculas /serie-tv/ | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/ilgeniodellostreaming_cam/pagina_peliculas_serie_tv.html
-   regex proposta: 20 titoli su 20 card | gruppi persi: categories, plot, quality, rating
-   non applicata al file: la funzione ha piu varianti di regex

### metalvideo
Sito: https://metalvideo.com
- indirizzo scritto nel canale: https://metalvideo.com
- ROTTO: peliculas /videos/latest | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/metalvideo/pagina_peliculas_videos_latest.html
-   nessuna regex sostitutiva trovata automaticamente in /videos/latest
- ROTTO: peliculas /videos/top | patron non trova titoli
-   campione della pagina salvato in rapporti/correzioni/metalvideo/pagina_peliculas_videos_top.html
-   nessuna regex sostitutiva trovata automaticamente in /videos/top

## DOMINIO PARCHEGGIATO (3)

### animealtadefinizione
Sito: https://www.domainname.de
- la home di https://www.domainname.de sembra un dominio in vendita o vuoto | motivo: frase "Domainname.de" | link: 23 | dimensione: 25306 | titolo: Buy & sell domains safely | Domainname.de

### italiafilm
Sito: https://italia-film.lifestyle
- la home di https://italia-film.lifestyle sembra un dominio in vendita o vuoto | motivo: pagina quasi vuota | link: 0 | dimensione: 1616 | titolo: nessuno

### serietvu
Sito: http://ww1.serietvu.live
- la home di http://ww1.serietvu.live sembra un dominio in vendita o vuoto | motivo: frase "abovedomains" | link: 1 | dimensione: 27698 | titolo: nessuno

## BLOCCO ANTI BOT (1)

### cinemalibero
Sito: https://cinemalibero.cafe
- peliculas /category/film/: il sito risponde con una pagina di sfida o di redirect via script (titolo "redirecting...", 1 link, 5638 byte): non e un cambio di struttura
- peliculas /category/serie-tv/: il sito risponde con una pagina di sfida o di redirect via script (titolo "redirecting...", 1 link, 5646 byte): non e un cambio di struttura
- peliculas /category/anime-giapponesi/: il sito risponde con una pagina di sfida o di redirect via script (titolo "redirecting...", 1 link, 5666 byte): non e un cambio di struttura
- peliculas /aggiornamenti-serie-tv/: il sito risponde con una pagina di sfida o di redirect via script (titolo "redirecting...", 1 link, 5659 byte): non e un cambio di struttura

## IRRAGGIUNGIBILE (12)

### altadefinizione
Sito: https://altadefinizione.nuovo.live
- findhost non ha dato un indirizzo partendo da https://altadefinizione.nuovo.live: Invalid URL '': No scheme supplied. Perhaps you meant https://?

### altadefinizionecommunity
Sito: https://altaregistrazione.net
- findhost non ha dato un indirizzo partendo da https://altaregistrazione.net: findhost non restituisce un indirizzo (pagina cambiata?)

### animeforce
Sito: https://www.animeforce.it
- il sito non risponde (tempo scaduto) (https://www.animeforce.it)

### animesaturn
Sito: https://www.animesaturn.net
- il sito non risponde (tempo scaduto) (https://www.animesaturn.net)

### animeworld
Sito: https://www.animeworld.ac
- il sito non risponde (tempo scaduto) (https://www.animeworld.ac)

### casacinema
Sito: https://casa-cinema.best
- il sito non risponde (tempo scaduto) (https://casa-cinema.best)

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

## CLOUDFLARE (3)

### cineblog01
Sito: https://cb01official.uno
- FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Timeout after 60.0 seconds. (https://cb01official.uno)

### lordchannel
Sito: https://lordchannel.net
- FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Timeout after 60.0 seconds. (https://lordchannel.net)

### toonitalia
Sito: https://toonitalia.xyz
- FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Timeout after 60.0 seconds. (https://toonitalia.xyz)

## NON VERIFICATO (6)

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

### la7
Sito: https://www.la7play.it
- indirizzo scritto nel canale: https://www.la7play.it
- home https://www.la7play.it: il sito non risponde (tempo scaduto)
- PROBLEMA: https://www.la7play.it/programmi rispondeva e ora no (il sito non risponde (tempo scaduto))
- PROBLEMA: https://www.la7play.it/film rispondeva e ora no (il sito non risponde (tempo scaduto))
- PROBLEMA: https://www.la7play.it/documentari rispondeva e ora no (il sito non risponde (tempo scaduto))
- PROBLEMA: https://www.la7play.it/tgla7/puntate rispondeva e ora no (il sito non risponde (tempo scaduto))
- PROBLEMA: https://www.la7play.it/coffee-tech rispondeva e ora no (il sito non risponde (tempo scaduto))
- PROBLEMA: https://www.la7play.it/ rispondeva e ora no (il sito non risponde (tempo scaduto))
- PROBLEMA: https://www.la7play.it/dirette/la7-cinema rispondeva e ora no (il sito non risponde (tempo scaduto))
- PROBLEMA: https://www.la7play.it rispondeva e ora no (il sito non risponde (tempo scaduto))
- nessun indirizzo controllabile senza parametri o accessi: canale a API con login o dati dinamici

### paramount
Sito: https://www.mtv.com

### streamingita
Sito: https://streamingita.homes

### vixsrc
Sito: https://vixsrc.to
- nessun indirizzo controllabile senza parametri o accessi: canale a API con login o dati dinamici

## OK (16)

### 1337x
Sito: https://1337x.to
- indirizzo scritto nel canale: https://1337x.to
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- OK: peliculas /movie-lib-sort/all/it/popularity/desc/all/1/ | 14 risultati
- OK: peliculas /movie-library/1/ | 25 risultati

### altadefinizione01
Sito: https://altadefinizione-01.ws
- OK: peliculas /lastnews/ | 102 risultati
- OK: peliculas /cinema/ | 102 risultati
- OK: peliculas /sub-ita/ | 102 risultati
- OK: peliculas /serie-tv/ | 102 risultati

### altadefinizioneclick
Sito: https://altadefinizionex.ink
- sito protetto da Cloudflare: pagine scaricate con FlareSolverr
- il sito reindirizza a un altro indirizzo: https://altadefinizionex.pro (in channels.json c'e https://altadefinizionex.ink)
- OK: peliculas /film/ | 30 risultati
- peliculas /serie-tv/: pagina non scaricata (FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Timeout after 60.0 seconds.)
- riga per channels.json: "altadefinizioneclick": "https://altadefinizionex.pro",

### bt4g
Sito: https://bt4gprx.com
- OK: peliculas /search?q=matrix&category=movie&page=rss&orderby=seeders | 15 risultati

### discoveryplus
Sito: https://www.discoveryplus.com
- OK: https://eu1-prod-direct.discoveryplus.com | html

### eurostreaming
Sito: https://eurostream.beer
- il sito reindirizza a un altro indirizzo: https://eurostream.buzz (in channels.json c'e https://eurostream.beer)
- OK: peliculas /category/anime-cartoni-animati/ | 18 risultati
- peliculas /aggiornamento-episodi-nuovi/: la pagina rimanda via script a https://eurostream.buzz/?p=23012, controllo quella
- OK: peliculas /aggiornamento-episodi-nuovi/ | 92 risultati
- attenzione: peliculas /aggiornamento-episodi-nuovi/, patronNext non trova la pagina successiva (puo essere l'ultima pagina)
- OK: peliculas /category/serie-tv-archive/ | 18 risultati
- riga per channels.json: "eurostreaming": "https://eurostream.buzz",

### hd4me
Sito: https://hd4me.net
- OK: peliculas /index | 4034 risultati

### justwatch
Sito: https://www.justwatch.com
- OK: https://www.justwatch.com/ | html
- non controllabile senza parametri: https://apis.justwatch.com/graphql (HTTP 400)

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
- OK: https://www.raiplay.it/palinsesto/onAir.json | json, struttura invariata
- OK: https://www.raiplay.it/dirette | html
- OK: https://www.raiplay.it/guidatv.json | json, struttura invariata
- OK: https://www.raiplay.it/guidatv | html
- OK: https://www.raiplay.it/tipologia/film/index.json | json, struttura invariata
- OK: https://www.raiplay.it/film | html
- OK: https://www.raiplay.it/tipologia/serieitaliane/index.json | json, struttura invariata
- OK: https://www.raiplay.it/serieitaliane | html
- OK: https://www.raiplay.it/tipologia/serieinternazionali/index.json | json, struttura invariata
- OK: https://www.raiplay.it/serieinternazionali | html

### streamingcommunity
Sito: https://streamingcommunityz.racing
- OK: Pagina film (sliders) | 30 titoli in props.sliders.0.titles
- OK: Pagina serie TV (sliders) | 30 titoli in props.sliders.0.titles
- OK: Archivio | 60 titoli in props.titles
- OK: Archivio film | 60 titoli in props.titles
- OK: Archivio serie TV | 60 titoli in props.titles
- OK: Archivio per nome | 60 titoli in props.titles
- OK: Ricerca | 60 titoli in props.titles
- OK: Generi | 20 titoli in props.genres
- OK: serie di esempio /it/titles/66745-la-sacra-reliquia | 1 stagioni, 2 episodi nella prima

### thepiratebay
Sito: https://apibay.org
- home https://apibay.org: FlareSolverr non ha superato la challenge: Error: Error solving the challenge. Timeout after 60.0 seconds.
- OK: https://apibay.org/q.php?q=matrix | json, struttura invariata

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

