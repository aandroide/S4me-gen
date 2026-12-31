# Controllo canali S4Me, 31/12/2026 14:36

27 canali in 285 secondi, 10 con errori, 9 protetti.

| Canale | Elenchi | Voci | Con TMDB | Link | Ricerca | Errori | Avvisi | Secondi |
|---|---|---|---|---|---|---|---|---|
| 1337x (protetto) | 4 | 27 | - | - | - | 0 | 3 | 2 |
| accuradio | 4 | 179 | - | - | 10 | 0 | 0 | 2 |
| altadefinizione01 (protetto) | 6 | 4 | - | - | - | 3 | 5 | - |
| altadefinizioneclick (protetto) | 4 | 0 | - | - | - | 1 | 5 | 3 |
| animesaturn | 6 | 186 | 153/180 | 1 | 1 | 0 | 0 | 23 |
| animeunity | 7 | 69 | 0/20 | 1 | 2 | 0 | 0 | 34 |
| animeworld | 10 | 279 | 176/199 | 1 | 41 | 0 | 0 | 41 |
| bitsearch | 7 | 0 | - | - | 0 | 9 | 1 | 219 |
| casacinema (protetto) | 4 | 4 | - | - | - | 3 | 3 | - |
| cineblog001 (protetto) | 5 | 4 | - | - | - | 3 | 4 | - |
| cineblog01 (protetto) | 12 | 0 | - | - | - | 0 | 13 | 8 |
| cinetecadibologna | 5 | 69 | 5/20 | 1 | 1 | 0 | 7 | 13 |
| discoveryplus | 3 | 19 | 0/10 | 0 | 0 | 2 | 1 | 4 |
| guardaseriecam (protetto) | 4 | 4 | - | - | - | 3 | 3 | - |
| hd4me | 3 | 44 | 19/19 | 1 | 1 | 0 | 1 | 8 |
| justwatch | 8 | 264 | 231/260 | 1 | 2 | 2 | 0 | 23 |
| la7 | 8 | 215 | 0/203 | 1 | 3 | 0 | 0 | 19 |
| mediasetplay | 10 | 399 | 0/240 | 0 | 21 | 5 | 0 | 13 |
| nyaa | 8 | 325 | 317/319 | 1 | 5 | 0 | 0 | 45 |
| plutotv | 3 | 598 | 0/497 | 1 | 96 | 0 | 0 | 14 |
| raiplay | 13 | 222 | 0/130 | 1 | 24 | 0 | 0 | 11 |
| streamingcommunity | 13 | 256 | 218/220 | 2 | 11 | 0 | 0 | 47 |
| thepiratebay (protetto) | 9 | 0 | - | - | 1 | 22 | 9 | 4 |
| tmdb | 6 | 74 | 20/20 | - | - | 0 | 0 | 7 |
| toonitalia (protetto) | 5 | 0 | - | - | - | 0 | 6 | 2 |
| tunein | 8 | 100 | - | - | 25 | 0 | 0 | 3 |
| videosky | 1 | 3 | 0/3 | 1 | 21 | 0 | 0 | 7 |

## Server

| Server | Buoni | Dove | Esito |
|---|---|---|---|
| diretto animesaturn | 1/1 | animesaturn | funziona |
| diretto animeworld | 2/2 | animeworld | funziona |
| diretto cinetecadibologna | 1/1 | cinetecadibologna | funziona |
| diretto justwatch | 1/1 | justwatch | funziona |
| diretto la7 | 1/1 | la7 | funziona |
| diretto raiplay | 2/2 | raiplay | funziona |
| diretto videosky | 1/2 | videosky | codice 403 al passo 1 |
| mega | 1/1 | hd4me | funziona |
| streamingcommunityws | 2/2 | animeunity, streamingcommunity | funziona |
| vixsrc | 2/2 | streamingcommunity | funziona |

## Errori
- **altadefinizione01**, Film (film): nel log: altadefinizione01: risposta non valida da /api/titoli?quale=tipo&val=movie&per=48&page=1
- **altadefinizione01**, Esplora (film) > Più votati: nel log: altadefinizione01: risposta non valida da /api/titoli?quale=discover&sort=voto&t=movie&per=48&page=1
- **altadefinizione01**, controllo: errore dello script di controllo: title).replace('\u2022', '').strip()[:35], 'serie' if x.contentType == 'tvshow' else 'film' if x.contentType == 'movie' else x.contentType))
  File "D:/a/S4me-gen/S4me-gen/strumenti/kodi_vero/dentro_kodi.py", line 267, in apri
    d = self.esame(lista, dove)
  File "D:/a/S4me-gen/S4me-gen/strumenti/kodi_vero/dentro_kodi.py", line 179, in esame
    if x.url and isinstance(x.url, str) and x.url.startswith('http') and re.search(r'\s|"|<', x.url):
AttributeError: 'str' object has no attribute 'url'

- **altadefinizioneclick**, Generi (film): nel log: genres: dropdown-menu non trovato, uso parse generico
- **bitsearch**, Film (film): nel log: HTTPSConnectionPool(host='bitsearch.eu', port=443): Read timed out. (read timeout=12)
- **bitsearch**, Film (film): nel log: Bitsearch, risposta non valida: errore di rete
- **bitsearch**, Film (film): elenco vuoto - dialog_notification: Bitsearch / Il sito non risponde (errore di rete)
- **bitsearch**, Aggiunti di recente (film): elenco vuoto - dialog_notification: Bitsearch / Il sito non risponde (errore di rete)
- **bitsearch**, 4K (film): elenco vuoto - dialog_notification: Bitsearch / Il sito non risponde (errore di rete)
- **bitsearch**, BluRay (film): elenco vuoto - dialog_notification: Bitsearch / Il sito non risponde (errore di rete)
- **bitsearch**, WEB-DL (film): elenco vuoto - dialog_notification: Bitsearch / Il sito non risponde (errore di rete)
- **bitsearch**, DVD (film): elenco vuoto - dialog_notification: Bitsearch / Il sito non risponde (errore di rete)
- **bitsearch**, Remux (film): elenco vuoto - dialog_notification: Bitsearch / Il sito non risponde (errore di rete)
- **casacinema**, Film (film): nel log: casacinema: risposta non valida da /api/titoli?quale=tipo&val=movie&per=48&page=1
- **casacinema**, Esplora (film) > Più votati: nel log: casacinema: risposta non valida da /api/titoli?quale=discover&sort=voto&t=movie&per=48&page=1
- **casacinema**, controllo: errore dello script di controllo: title).replace('\u2022', '').strip()[:35], 'serie' if x.contentType == 'tvshow' else 'film' if x.contentType == 'movie' else x.contentType))
  File "D:/a/S4me-gen/S4me-gen/strumenti/kodi_vero/dentro_kodi.py", line 267, in apri
    d = self.esame(lista, dove)
  File "D:/a/S4me-gen/S4me-gen/strumenti/kodi_vero/dentro_kodi.py", line 179, in esame
    if x.url and isinstance(x.url, str) and x.url.startswith('http') and re.search(r'\s|"|<', x.url):
AttributeError: 'str' object has no attribute 'url'

- **cineblog001**, Film (film): nel log: cineblog001: risposta non valida da /api/titoli?quale=tipo&val=movie&per=48&page=1
- **cineblog001**, Esplora (film) > Più votati: nel log: cineblog001: risposta non valida da /api/titoli?quale=discover&sort=voto&t=movie&per=48&page=1
- **cineblog001**, controllo: errore dello script di controllo: title).replace('\u2022', '').strip()[:35], 'serie' if x.contentType == 'tvshow' else 'film' if x.contentType == 'movie' else x.contentType))
  File "D:/a/S4me-gen/S4me-gen/strumenti/kodi_vero/dentro_kodi.py", line 267, in apri
    d = self.esame(lista, dove)
  File "D:/a/S4me-gen/S4me-gen/strumenti/kodi_vero/dentro_kodi.py", line 179, in esame
    if x.url and isinstance(x.url, str) and x.url.startswith('http') and re.search(r'\s|"|<', x.url):
AttributeError: 'str' object has no attribute 'url'

- **discoveryplus**, Programmi (film) > Giallo: elenco vuoto (codice 403)
- **discoveryplus**, link: nessun link trovato in 2 titoli: NOVE; Real Time
- **guardaseriecam**, Serie TV (serie): nel log: guardaseriecam: risposta non valida da /api/titoli?quale=tipo&val=tv&per=48&page=1
- **guardaseriecam**, Esplora (serie) > Più votati: nel log: guardaseriecam: risposta non valida da /api/titoli?quale=discover&sort=voto&t=tv&per=48&page=1
- **guardaseriecam**, controllo: errore dello script di controllo: title).replace('\u2022', '').strip()[:35], 'serie' if x.contentType == 'tvshow' else 'film' if x.contentType == 'movie' else x.contentType))
  File "D:/a/S4me-gen/S4me-gen/strumenti/kodi_vero/dentro_kodi.py", line 267, in apri
    d = self.esame(lista, dove)
  File "D:/a/S4me-gen/S4me-gen/strumenti/kodi_vero/dentro_kodi.py", line 179, in esame
    if x.url and isinstance(x.url, str) and x.url.startswith('http') and re.search(r'\s|"|<', x.url):
AttributeError: 'str' object has no attribute 'url'

- **justwatch**, Film (film) > Balle spaziali: nel log: JustWatch {'data': {'getPlayInformation': {'streams': None, 'expirationTime': None, 'errorCode': 'GEO_RESTRICTED', 'offer': None}}}
- **justwatch**, link: nessun link trovato in 4 titoli: Balle spaziali; Rain Man - L'uomo della pioggia; Balle spaziali; Thelma & Louise
- **mediasetplay**, Tutti i Film (film) > Divergent: KeyError: 'response' (mediasetplay.py:451)
- **mediasetplay**, Tutti i Film (film) > Tarzan: KeyError: 'response' (mediasetplay.py:451)
- **mediasetplay**, Fiction e Serie Tv del momento (serie) > Montmartre > Montmartre > Episodio 1 [4 Giugno]: KeyError: 'response' (mediasetplay.py:451)
- **mediasetplay**, link: nessun link trovato in 4 titoli: Rete 4; Canale 5; Divergent; Tarzan
- **mediasetplay**, link: nessun link trovato in 2 titoli: Montmartre; Montmartre
- **thepiratebay**, Film (film): nel log: **NOT** able to load the JSON
- **thepiratebay**, Film (film): nel log: \kodi\system\python\Lib\json\__init__.py", line 370, in loads return cls(**kw).decode(s) File "C:\kodi\system\python\Lib\json\decoder.py", line 337, in decode obj, end = self.raw_decode(s, idx=_w(s, 0).end()) File "C:\kodi\system\python\Lib\json\decoder.py", line 355, in raw_decode raise JSONDecodeError("Expecting value", s, err.value) from None json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0) 
- **thepiratebay**, Film (film): nel log: ERROR STACK FrameInfo(frame=<frame at 0x000001D69D610E40, file 'C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', line 211, code _cerca>, filename='C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', lineno=211, function='_cerca', code_context=[" return _api('/q.php?' + support.urlencode(params))\n"], index=0)
- **thepiratebay**, Film (film): nel log: risposta non valida: /q.php?q=ita&cat=202
- **thepiratebay**, Film (film): nel log: ERROR STACK FrameInfo(frame=<frame at 0x000001D69D610900, file 'C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', line 211, code _cerca>, filename='C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', lineno=211, function='_cerca', code_context=[" return _api('/q.php?' + support.urlencode(params))\n"], index=0)
- **thepiratebay**, Film (film): nel log: risposta non valida: /q.php?q=ita&cat=201
- **thepiratebay**, Film (film): nel log: ERROR STACK FrameInfo(frame=<frame at 0x000001D69E174740, file 'C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', line 211, code _cerca>, filename='C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', lineno=211, function='_cerca', code_context=[" return _api('/q.php?' + support.urlencode(params))\n"], index=0)
- **thepiratebay**, Film (film): nel log: risposta non valida: /q.php?q=ita&cat=207
- **thepiratebay**, Film (film): nel log: risposta non valida: /q.php?q=ita&cat=210
- **thepiratebay**, Film (film): nel log: risposta non valida: /q.php?q=ita&cat=209
- **thepiratebay**, Film (film): nel log: risposta non valida: /q.php?q=ita&cat=211
- **thepiratebay**, Aggiunti di recente (film): nel log: ERROR STACK FrameInfo(frame=<frame at 0x000001D69C87EFF0, file 'C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', line 211, code _cerca>, filename='C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', lineno=211, function='_cerca', code_context=[" return _api('/q.php?' + support.urlencode(params))\n"], index=0)
- **thepiratebay**, Aggiunti di recente (film): nel log: ERROR STACK FrameInfo(frame=<frame at 0x000001D69C15BDE0, file 'C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', line 211, code _cerca>, filename='C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', lineno=211, function='_cerca', code_context=[" return _api('/q.php?' + support.urlencode(params))\n"], index=0)
- **thepiratebay**, Serie TV (serie): nel log: ERROR STACK FrameInfo(frame=<frame at 0x000001D6A04AD3C0, file 'C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', line 211, code _cerca>, filename='C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', lineno=211, function='_cerca', code_context=[" return _api('/q.php?' + support.urlencode(params))\n"], index=0)
- **thepiratebay**, Serie TV (serie): nel log: risposta non valida: /q.php?q=ita&cat=208
- **thepiratebay**, Serie TV (serie): nel log: risposta non valida: /q.php?q=ita&cat=205
- **thepiratebay**, Serie TV (serie): nel log: ERROR STACK FrameInfo(frame=<frame at 0x000001D699938390, file 'C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', line 211, code _cerca>, filename='C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', lineno=211, function='_cerca', code_context=[" return _api('/q.php?' + support.urlencode(params))\n"], index=0)
- **thepiratebay**, Serie TV (serie): nel log: risposta non valida: /q.php?q=ita&cat=212
- **thepiratebay**, Aggiunti di recente (serie): nel log: ERROR STACK FrameInfo(frame=<frame at 0x000001D6A0FDA8C0, file 'C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', line 211, code _cerca>, filename='C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', lineno=211, function='_cerca', code_context=[" return _api('/q.php?' + support.urlencode(params))\n"], index=0)
- **thepiratebay**, Aggiunti di recente (serie): nel log: ERROR STACK FrameInfo(frame=<frame at 0x000001D6A0FCF440, file 'C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', line 211, code _cerca>, filename='C:\\kodi\\portable_data\\addons\\plugin.video.s4me\\channels\\thepiratebay.py', lineno=211, function='_cerca', code_context=[" return _api('/q.php?' + support.urlencode(params))\n"], index=0)
- **thepiratebay**, Cerca "amore": nel log: risposta non valida: /q.php?q=amore+ita&cat=201%2C202%2C207%2C209%2C210%2C211%2C205%2C208%2C212%2C299
- **thepiratebay**, Cerca "amore": nel log: risposta non valida: /q.php?q=amore+italian&cat=201%2C202%2C207%2C209%2C210%2C211%2C205%2C208%2C212%2C299

## Avvisi da guardare
- **1337x**, Film ITA (film): sito protetto: serve la verifica, qui non si fa
- **1337x**, Serie TV (serie) > M: sito protetto: serve la verifica, qui non si fa
- **1337x**, Cerca "amore": ricerca protetta: serve la verifica, qui non si fa
- **altadefinizione01**, Film (film): sito protetto: serve la verifica, qui non si fa
- **altadefinizione01**, Al cinema (film): sito protetto: serve la verifica, qui non si fa
- **altadefinizione01**, I più visti (film): sito protetto: serve la verifica, qui non si fa
- **altadefinizione01**, Lista film A/Z (film): sito protetto: serve la verifica, qui non si fa
- **altadefinizione01**, Esplora (film) > Più votati: sito protetto: serve la verifica, qui non si fa
- **altadefinizioneclick**, Film (film): sito protetto: serve la verifica, qui non si fa
- **altadefinizioneclick**, Generi (film): sito protetto: serve la verifica, qui non si fa
- **altadefinizioneclick**, Serie TV (serie): sito protetto: serve la verifica, qui non si fa
- **altadefinizioneclick**, Generi (serie): sito protetto: serve la verifica, qui non si fa
- **altadefinizioneclick**, Cerca "amore": ricerca protetta: serve la verifica, qui non si fa
- **bitsearch**, tempo: canale lento: controllo fermato dopo 170 secondi
- **casacinema**, Film (film): sito protetto: serve la verifica, qui non si fa
- **casacinema**, Cinema (film): sito protetto: serve la verifica, qui non si fa
- **casacinema**, Esplora (film) > Più votati: sito protetto: serve la verifica, qui non si fa
- **cineblog001**, Film (film): sito protetto: serve la verifica, qui non si fa
- **cineblog001**, Al cinema (film): sito protetto: serve la verifica, qui non si fa
- **cineblog001**, Top (film): sito protetto: serve la verifica, qui non si fa
- **cineblog001**, Esplora (film) > Più votati: sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Film (film): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, HD (film): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Genere (film): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Anni (film): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Ultimi Aggiunti (film): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Popolari (film): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Italiani (film): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Serie TV (serie): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Per Genere (serie): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Per anno (serie): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Ultime Aggiunte (serie): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Documentari (film): sito protetto: serve la verifica, qui non si fa
- **cineblog01**, Cerca "amore": ricerca protetta: serve la verifica, qui non si fa
- **cinetecadibologna**, Film (film): titolo diverso da TMDB (1 su 10): Official Film : Recording Historical... -> 2019 Masters Official Film
- **cinetecadibologna**, Film (film): solo 1 titoli su 10 riconosciuti da TMDB, per esempio: Exercícios de cavalaria em Torres Novas; Aus Moskaus Leben im Jahre 1918; Residence royale à Sant'Anna di...; A. Drankoff St. Petersburg
- **cinetecadibologna**, Film (film) > Successivo: titolo diverso da TMDB (1 su 10): 8 = 12 -> Sabrina 12/8
- **cinetecadibologna**, Film (film) > Successivo: solo 3 titoli su 10 riconosciuti da TMDB, per esempio: A Firenze di novembre; Aida a Caracalla; Al di là dei sensi; Albanesi d'Italia
- **cinetecadibologna**, Anni (film) > '60: titolo diverso da TMDB (1 su 10): 8 = 12 -> Sabrina 12/8
- **cinetecadibologna**, Anni (film) > '60: solo 4 titoli su 10 riconosciuti da TMDB, per esempio: 19 novembre 1969 sciopero; 42° raduno nazionale Alpini in congedo; 600.000 anni sulla Terra; A Firenze di novembre
- **cinetecadibologna**, Anni (film) > '60 > Successivo: solo 3 titoli su 10 riconosciuti da TMDB, per esempio: Arte senza pace; Assurdo, l'; Avventura del Sarca; Bambini di Napoli, i
- **discoveryplus**, Cerca "real time": la ricerca non trova un titolo preso dallo stesso canale (risposte: 403, 403, 403, 403)
- **guardaseriecam**, Serie TV (serie): sito protetto: serve la verifica, qui non si fa
- **guardaseriecam**, Popolari (serie): sito protetto: serve la verifica, qui non si fa
- **guardaseriecam**, Esplora (serie) > Più votati: sito protetto: serve la verifica, qui non si fa
- **hd4me**, Film (film): titolo diverso da TMDB (1 su 9): Le femmine sono nate per fare l’amore (1972)  -> Au Pair Girls
- **thepiratebay**, Film (film): sito protetto: serve la verifica, qui non si fa
- **thepiratebay**, Aggiunti di recente (film): sito protetto: serve la verifica, qui non si fa
- **thepiratebay**, 4K (film): sito protetto: serve la verifica, qui non si fa
- **thepiratebay**, HD (film): sito protetto: serve la verifica, qui non si fa
- **thepiratebay**, DVD (film): sito protetto: serve la verifica, qui non si fa
- **thepiratebay**, Serie TV (serie): sito protetto: serve la verifica, qui non si fa
- **thepiratebay**, Aggiunti di recente (serie): sito protetto: serve la verifica, qui non si fa
- **thepiratebay**, 4K (serie): sito protetto: serve la verifica, qui non si fa
- **thepiratebay**, HD (serie): sito protetto: serve la verifica, qui non si fa
- **toonitalia**, Anime (undefined): sito protetto: serve la verifica, qui non si fa
- **toonitalia**, Anime ITA (undefined): sito protetto: serve la verifica, qui non si fa
- **toonitalia**, Anime Sub-ITA (undefined): sito protetto: serve la verifica, qui non si fa
- **toonitalia**, Film Animazione (undefined): sito protetto: serve la verifica, qui non si fa
- **toonitalia**, Serie TV (serie): sito protetto: serve la verifica, qui non si fa
- **toonitalia**, Cerca "amore": ricerca protetta: serve la verifica, qui non si fa

## Titoli non riconosciuti da TMDB
- **animesaturn** (48): .hack//G.U. Returner; .hack//Intermezzo; .hack//Unison; 'Tis Time for 'Torture,' Princess 2; 12-sai.: Chicchana Mune no Tokimeki 2; 2200 Cat Country Japan; 7 Seeds 2; 7 Seeds 2; 86: Eighty Six 2; 86: Eighty Six Special; A Couple of Cuckoos 2; A Day Before Us 2
- **animeworld** (41): Sword Art Online 2; Baby Steps 2; Assassination Classroom 2; Asura Cryin' 2; A Will Eternal Final Season; Bleach: Sennen Kessen-hen - Kashin-tan; Throne of Seal 2; A Will Eternal Final Season; Bleach: Sennen Kessen-hen - Kashin-tan; Ace of Diamond Act II 2 Part 2; Spare Me, Great Lord! 3; Grotesqqque
- **cinetecadibologna** (24): Exercícios de cavalaria em Torres Novas; Aus Moskaus Leben im Jahre 1918; Residence royale à Sant'Anna di...; A. Drankoff St. Petersburg; Escenas de la guerra 1914-18; 1892-1972 : Ottant'anni di lotta; 19 novembre 1969 sciopero; 42° raduno nazionale Alpini in congedo; 600.000 anni sulla Terra; A Firenze di novembre; Aida a Caracalla; Al di là dei sensi
- **justwatch** (12): Junior (2011) (2011); Little Death (1995); Carnevale di anime (1962); Domani arriva Babbo Natale (1999); Due West (2019); Oliver Stone - USA, la storia mai raccontata (2012); Spy Smasher; Government Agents vs Phantom Legion; The New Adventures of Tarzan; The Hurricane Express; SOS Coast Guard; L'ombra dell'aquila
- **nyaa** (2): Naruto Yabai Intégrale; Puella Magi Madoka Magica Trilogia Movie (2012)
- **streamingcommunity** (2): L'ora del diavolo; Made in Corea

## Errori nel log di Kodi
- Traceback (most recent call last): File "C:\kodi\portable_data\addons\plugin.video.s4me\core\jsontools.py", line 32, in load value = json.loads(*args, **kwargs) File "C:\kodi\system\python\Lib\json\__init__.py", line 341, in loads raise TypeError(f'the JSON object must be str, bytes or bytearray, ' TypeError: the JSON object must be str, bytes or bytearray, not bool 
- Traceback (most recent call last): File "C:\kodi\portable_data\addons\plugin.video.s4me\core\jsontools.py", line 32, in load value = json.loads(*args, **kwargs) File "C:\kodi\system\python\Lib\json\__init__.py", line 370, in loads return cls(**kw).decode(s) File "C:\kodi\system\python\Lib\json\decoder.py", line 337, in decode obj, end = self.raw_decode(s, idx=_w(s, 0).end()) File "C:\kodi\system\p
