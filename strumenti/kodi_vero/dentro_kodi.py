# -*- coding: utf-8 -*-
# Controllo dei canali di S4Me. Gira dentro Kodi (lo avvia controllo_canali.py), apre solo elenchi: non riproduce,
# non scarica, non tocca l'account Trakt e non fa partire le verifiche Cloudflare.
# Argomenti: cartella dei risultati, canali separati da virgola. Un file JSON per canale.
import sys, os, re, json, time, traceback, difflib, warnings, unicodedata
import xbmc, xbmcvfs
xbmc.translatePath = xbmcvfs.translatePath
xbmc.validatePath = xbmcvfs.validatePath
xbmc.makeLegalFilename = xbmcvfs.makeLegalFilename
ADDON = xbmcvfs.translatePath('special://home/addons/plugin.video.s4me/')
sys.path.insert(0, ADDON)
sys.path.insert(0, ADDON + 'lib')

USCITA, CANALI = sys.argv[1], sys.argv[2].split(',')
sys.argv = ['plugin://plugin.video.s4me/', '-1', '']   # come quando lo apre Kodi
TEMPO_CANALE = 170                                   # secondi al massimo per canale
MENU_MAX = {'accuradio': 4, 'animeunity': 4, 'tunein': 4, 'mediasetplay': 9, 'justwatch': 8, 'raiplay': 7}
PAUSA = {'animeunity': 2.5}
# canali delle emittenti e della musica: i titoli arrivano dal loro sito, senza TMDB
SENZA_TMDB = ('accuradio', 'tunein', 'videosky', 'la7', 'mediasetplay', 'raiplay', 'plutotv', 'discoveryplus')
# il primo titolo di questi canali e' una diretta, che la ricerca non guarda: si cerca sempre questo.
# "l'isola" prova anche l'apostrofo, che manda in errore il sito di Sky
RICERCA_FISSA = {'plutotv': 'south park', 'videosky': "l'isola"}
LOG_NORMALE = re.compile(r'gave no results|did not give|results for the page|ERROR ####')
TIPI = ('movie', 'tvshow', 'episode', 'season')
PROTETTO = re.compile(r'just a moment|cf-chl|ddos-guard|attention required|checking your browser', re.I)
ALTRA_PAGINA = re.compile(r'rel=["\']?next|/page/2/?["\']|[?&](?:page|p)=2["\'&]', re.I)
NON_APRIRE = re.compile(r'^(play|filter|new_search|filtro|add_|channel_config|setting|open_|delete|remove|mark|login|download|continua_guardare|menu_trakt|save|segna|vota)', re.I)

from core import s4me_assistant
s4me_assistant.is_enabled = lambda *a, **k: False    # niente verifiche dei siti protetti
from core import httptools, autoplay, servertools, scrapertools
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import prova_video
from core.item import Item
from platformcode import platformtools, logger, config
autoplay.start = lambda *a, **k: None                # niente riproduzione automatica
platformtools.play_video = lambda *a, **k: None
finestre = []
for nome, risposta in (('dialog_ok', True), ('dialog_yesno', False), ('dialog_select', -1), ('dialog_multiselect', None),
                       ('dialog_input', None), ('dialog_numeric', None), ('dialog_notification', None), ('itemlist_refresh', None),
                       ('itemlist_update', None), ('show_channel_settings', None), ('show_video_info', None), ('show_recaptcha', None)):
    if hasattr(platformtools, nome):
        setattr(platformtools, nome, (lambda n, r: lambda *a, **k: (finestre.append('%s: %s' % (n, ' / '.join(str(x) for x in a[:2])[:200])), r)[1])(nome, risposta))
httptools.HTTPTOOLS_DEFAULT_DOWNLOAD_TIMEOUT = 12

pagine, errori_log = [], []
_scarica = httptools.downloadpage


def scarica(url, **opt):
    r = _scarica(url, **opt)
    try:
        dati = r.data if isinstance(r.data, str) else ''
        codice = r.code if str(r.code).isdigit() else 0      # senza risposta httptools mette qui il testo dell'errore
        testa = dict((str(a).lower(), str(b).lower()) for a, b in dict(r.headers or {}).items())
        if int(codice) in (403, 503) and ('cloudflare' in testa.get('server', '') or 'cf-mitigated' in testa):
            dati = 'just a moment ' + dati       # httptools svuota la pagina di verifica
        pagine.append((str(url).split('|')[0], int(codice), dati))
    except Exception:
        pass
    return r


httptools.downloadpage = scarica
_errore = logger.error


def errore(*a):
    errori_log.append(' '.join(str(x) for x in a)[-700:])
    _errore(*a)


logger.error = errore


def pulito(t):
    return re.sub(r'\s+', ' ', re.sub(r'\[/?(?:B|I|COLOR|UPPERCASE|LOWERCASE|CR)[^\]]*\]', '', str(t or ''))).strip()


def nudo(t):
    t = unicodedata.normalize('NFKD', pulito(t).lower())
    return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in t if not unicodedata.combining(c))).strip()


def somiglia(a, b):
    a, b = nudo(a), nudo(b)
    if not a or not b:
        return 1.0                                   # altri alfabeti: non si giudica
    if a in b or b in a:
        return 1.0
    return difflib.SequenceMatcher(None, a, b).ratio()


AVANTI = pulito(config.get_localized_string(30992)).lower()


def e_avanti(x):
    # le voci di pagina 2 ereditano nextPage: si guarda il titolo
    t = pulito(x.title).lower()
    return t.startswith((AVANTI, 'successiv', 'pagina successiva', 'prossima pagina'))   # AVANTI e nella lingua di Kodi


def contenuti(lista):
    return [x for x in lista if x.action in ('findvideos', 'episodios', 'check', 'seasons') and (x.fulltitle or x.contentSerieName or x.contentTitle) and not e_avanti(x) and x.contentType in TIPI]


class Canale(object):
    def __init__(self, nome):
        self.nome, self.fine = nome, time.time() + TEMPO_CANALE
        self.r = {'canale': nome, 'errori': [], 'avvisi': [], 'menu': [], 'dettagli': [], 'senza_tmdb': [], 'link': [], 'saltati': 0}
        self.primo, self.primi = None, {}
        self.muto = 0

    def segna(self, tipo, dove, cosa):
        v = {'dove': dove, 'cosa': cosa}
        if v not in self.r[tipo]:
            self.r[tipo].append(v)

    def segna_log(self, dove, cosa):
        # lo stesso messaggio in dieci elenchi si scrive una volta
        if cosa not in [v['cosa'] for v in self.r['errori']]:
            self.segna('errori', dove, cosa)

    def chiama(self, item, dove, azione=None):
        # apre una voce come farebbe Kodi. Ritorna la lista, None se c'e' stato un errore
        azione = azione or item.action
        funzione = getattr(self.modulo, azione, None)
        if not funzione and azione == 'findvideos':
            funzione = servertools.find_video_items
        if not funzione:
            self.segna('errori', dove, "azione '%s' inesistente nel canale" % azione)
            return None
        del pagine[:], errori_log[:], finestre[:]
        time.sleep(PAUSA.get(self.nome, 0.2))
        t = time.time()
        try:
            with warnings.catch_warnings(record=True) as w:
                warnings.simplefilter('always')
                try:
                    lista = funzione(item.clone()) or []
                finally:
                    for x in w:
                        if 'plugin.video.s4me' in str(x.filename) and 'lib' not in str(x.filename) and issubclass(x.category, (SyntaxWarning, DeprecationWarning, FutureWarning)):
                            self.segna('avvisi', dove, 'avviso Python %s:%s %s' % (os.path.basename(x.filename), x.lineno, x.message))
        except Exception as e:
            protetto = any(PROTETTO.search(p[2][:6000]) and p[1] in (403, 429, 503) for p in pagine)
            rete = [p for p in pagine if not p[1] or p[1] >= 500 or p[1] in (403, 429)]
            riga = traceback.extract_tb(sys.exc_info()[2])
            nostra = [x for x in riga if 'plugin.video.s4me' in x[0]] or riga
            testo = '%s: %s (%s:%s)' % (type(e).__name__, str(e)[:200], os.path.basename(nostra[-1][0]), nostra[-1][1])
            if protetto:
                self.r['protetto'] = True
                self.segna('avvisi', dove, 'sito protetto: serve la verifica, qui non si fa')
            elif rete:
                self.segna('errori', dove, 'sito non raggiungibile: codice %s %s' % (rete[-1][1], rete[-1][0][:90]))
            else:
                self.segna('errori', dove, testo)
            return None
        if not isinstance(lista, list):
            # support.thumb su un elenco vuoto torna un testo: succede quando il sito non risponde
            if any(p[1] == 200 for p in pagine):
                self.segna('errori', dove, 'il canale non torna un elenco ma: %s' % str(lista)[:80])
            lista = []
        self.tempo = time.time() - t
        if pagine:
            self.muto = 0 if any(str(p[1]).isdigit() and 0 < int(p[1]) < 500 for p in pagine) else self.muto + 1
        if any(PROTETTO.search(p[2][:6000]) and p[1] in (403, 429, 503) for p in pagine):
            self.r['protetto'] = True
        for x in errori_log:
            if x.strip() and not LOG_NORMALE.search(x):
                self.segna_log(dove, 'nel log: ' + re.sub(r'\s+', ' ', x)[-420:])
        return lista

    def esame(self, lista, dove):
        # regole del framework su ogni voce, poi confronto con TMDB
        titoli_html, url_male, vuoti = [], [], 0
        for x in lista:
            t = pulito(x.title)
            if not t:
                vuoti += 1
            if re.search(r'<[a-z/][^>]*>|&(?:amp|quot|#\d+|nbsp|lt|gt);', t):
                titoli_html.append(t[:90])
            if x.url and isinstance(x.url, str) and x.url.startswith('http') and re.search(r'\s|"|<', x.url):
                url_male.append(x.url[:110])
            try:
                y = Item().fromurl(x.tourl())
                if y.action != x.action or y.url != x.url:
                    self.segna('errori', dove, 'voce che cambia passando da Kodi: ' + t[:70])
            except Exception as e:
                self.segna('errori', dove, 'voce non salvabile in JSON (%s): %s' % (str(e)[:80], t[:60]))
            if x.action and x.channel == self.nome and not hasattr(self.modulo, x.action) and x.action not in ('findvideos', 'play', 'add_pelicula_to_library', 'add_serie_to_library', 'save_download') and not x.action.startswith('add_'):
                self.segna('errori', dove, "azione '%s' inesistente nel canale" % x.action)
        if vuoti:
            self.segna('errori', dove, '%d voci senza titolo' % vuoti)
        if titoli_html:
            self.segna('errori', dove, 'codice HTML nei titoli: ' + '; '.join(titoli_html[:3]))
        if url_male:
            self.segna('errori', dove, 'indirizzi sbagliati: ' + '; '.join(url_male[:2]))
        c = contenuti(lista)
        d = {'voci': len(lista), 'contenuti': len(c), 'tmdb': 0}
        if self.nome == 'animeunity':           # "Ultimi Episodi" cerca su TMDB solo quando si apre l'episodio: vedi dettaglio
            c = [x for x in c if x.contentType != 'episode']
        if c and self.nome not in SENZA_TMDB:
            diversi, tipi, anni, senza = [], [], [], []
            for x in c:
                i = x.infoLabels
                if not i['tmdb_id']:
                    senza.append(pulito(x.fulltitle or x.title)[:50])
                    v = [pulito(x.title)[:120], pulito(x.contentSerieName or x.contentTitle or x.fulltitle)[:90], str(i['year'] or ''), x.contentType, str(x.url)[:140]]
                    if v not in self.r['senza_tmdb']:
                        self.r['senza_tmdb'].append(v)
                    continue
                d['tmdb'] += 1
                sito = x.fulltitle or x.show or x.title
                nomi = [i['title'], i['originaltitle'], i['tvshowtitle'], x.contentSerieName]
                nomi = [n for n in (i['title'], i['originaltitle'], i['tvshowtitle']) if n]
                if nomi and max(somiglia(re.sub(r'\(.*?\)|\[.*?\]', '', str(sito)), n) for n in nomi) < 0.5:
                    diversi.append('%s -> %s' % (pulito(sito)[:45], pulito(nomi[0])[:45]))
                m = i['mediatype']
                if m in ('movie', 'tvshow') and x.contentType in ('movie', 'tvshow') and ((x.action == 'episodios') != (m == 'tvshow')) and x.action in ('episodios',):
                    tipi.append('%s: %s con azione %s' % (pulito(sito)[:45], m, x.action))
            if diversi:
                self.segna('avvisi', dove, 'titolo diverso da TMDB (%d su %d): %s' % (len(diversi), len(c), '; '.join(diversi[:4])))
            if tipi:
                self.segna('errori', dove, 'film o serie scambiati (%d): %s' % (len(tipi), '; '.join(tipi[:3])))
            if len(c) >= 5 and d['tmdb'] < len(c) * 0.5:
                self.segna('avvisi', dove, 'solo %d titoli su %d riconosciuti da TMDB, per esempio: %s' % (d['tmdb'], len(c), '; '.join(senza[:4])))
        return d

    def successiva(self, lista, dove, d):
        avanti = [x for x in lista if e_avanti(x)]
        html = [p for p in pagine if ALTRA_PAGINA.search(p[2])]
        if not avanti:
            if html and d['contenuti'] >= 10:
                self.segna('avvisi', dove, 'il sito sembra avere altre pagine ma manca "Successivo" (%s)' % html[-1][0][:90])
            return
        if len(avanti) > 1:
            self.segna('errori', dove, 'due o piu voci "Successivo"')
        prima = set((x.url, pulito(x.title)) for x in lista if x not in avanti)
        chiavi = set(pulito(x.title) for x in lista if x not in avanti)
        seconda = self.chiama(avanti[0], dove + ' > Successivo')
        if seconda is None:
            return
        nuove = [x for x in seconda if not e_avanti(x)]
        d['pagina2'] = len(nuove)
        if not nuove:
            self.segna('errori', dove, '"Successivo" apre una pagina vuota (%s)' % str(avanti[0].url)[:110])
            return
        uguali = len([x for x in nuove if (x.url, pulito(x.title)) in prima and pulito(x.title) in chiavi])
        if uguali > len(nuove) * 0.6:
            self.segna('errori', dove, '"Successivo" ripete la stessa pagina: %d voci uguali su %d' % (uguali, len(nuove)))
        self.esame(nuove, dove + ' > Successivo')

    def apri(self, item, dove, livello=0):
        lista = self.chiama(item, dove)
        if lista is None:
            return
        tempo = self.tempo
        if not lista:
            if any(q.startswith(('dialog_input', 'dialog_select', 'dialog_numeric', 'show_')) for q in finestre):
                self.r['menu'].append({'dove': dove, 'voci': 0, 'secondi': round(tempo, 1)})
                return                               # voce che chiede qualcosa all'utente: vuota e' giusto
            if self.r.get('protetto'):
                self.segna('avvisi', dove, 'sito protetto: serve la verifica, qui non si fa')
            else:
                cod = ' (codice %s)' % pagine[-1][1] if pagine else ''
                self.segna('errori', dove, 'elenco vuoto' + cod + (' - ' + finestre[-1][:120] if finestre else ''))
            self.r['menu'].append({'dove': dove, 'voci': 0, 'secondi': round(tempo, 1)})
            return
        lette = list(pagine)
        d = self.esame(lista, dove)
        c = contenuti(lista)
        pagine[:] = lette
        if c or any(e_avanti(x) for x in lista):
            self.successiva(lista, dove, d)
        elif livello < 1:
            figli = [x for x in lista if x.channel == self.nome and x.action and x.action not in ('findvideos', 'play') and not NON_APRIRE.match(x.action)]
            if figli:
                x = figli[len(figli) // 2]
                self.apri(x, dove + ' > ' + pulito(x.title)[:40], livello + 1)
        d.update(dove=dove, secondi=round(tempo, 1))
        self.r['menu'].append(d)
        if c and not self.primo:
            self.primo = [x for x in c if len(nudo(x.fulltitle or x.title)) > 5][:1] or c[:1]
            self.primo = self.primo[0]
        for y in c or []:
            if y.contentType not in self.primi and len(nudo(y.fulltitle or y.title)) > 5:
                self.primi[y.contentType] = y
        fatti = [x['tipo'] for x in self.r['dettagli'] if x['ok']]
        for tipo in ('findvideos', 'episodios') if self.nome != 'tmdb' else ():    # i link di tmdb arrivano dalla ricerca globale
            prove = [x for x in c if (x.action == tipo or (tipo == 'episodios' and x.action in ('check', 'seasons')))]
            if tipo in fatti or not prove or len([x for x in self.r['dettagli'] if x['tipo'] == tipo]) >= 4 or time.time() > self.fine:
                continue
            for x in prove[:2]:
                if self.dettaglio(x, tipo, dove):
                    break

    def raccogli(self, lista, nome):
        # link da passare al controllo dei server, tre per server
        diretti = [y for y in lista or [] if (y.server or '').lower() == 'directo' and y.url and not y.drm]
        if diretti and self.nome not in ('tunein', 'accuradio', 'plutotv', 'discoveryplus') and len([1 for q in self.r['link'] if q['server'].startswith('diretto')]) < 2:
            y = diretti[0]
            try:
                z = self.modulo.play(y.clone()) if hasattr(self.modulo, 'play') else [y]
                z = [q for q in (z if isinstance(z, list) else [z]) if q]
                u = z[0].url if z and hasattr(z[0], 'url') else z[0][1] if z else ''
                if u and not (hasattr(z[0], 'drm') and z[0].drm):
                    v = {'server': 'diretto ' + self.nome, 'url': u, 'titolo': nome, 'canale': self.nome, 'password': ''}
                    if re.search(r'[~?&=]exp(?:ires)?=\d', u):
                        try:
                            v['subito'] = prova_video.video_vero(u)
                        except Exception as e:
                            v['subito'] = (False, '%s: %s' % (type(e).__name__, str(e)[:150]))
                    self.r['link'].append(v)
            except Exception as e:
                self.segna('errori', nome, 'apertura del video: %s: %s' % (type(e).__name__, str(e)[:150]))
        for y in lista or []:
            if y.server and y.url and isinstance(y.url, str) and y.server.lower() not in ('directo', 'local', 'torrent'):
                if len([1 for q in self.r['link'] if q['server'] == y.server.lower()]) < 3 and y.url not in [q['url'] for q in self.r['link']]:
                    if hasattr(self.modulo, 'play'):    # link intermedi: li apre il canale, come quando si sceglie la voce
                        try:
                            z = self.modulo.play(y.clone())
                            z = [q for q in (z if isinstance(z, list) else [z]) if hasattr(q, 'url') and q.url]
                        except Exception as e:
                            self.segna('errori', nome, 'apertura del link %s: %s: %s' % (y.server, type(e).__name__, str(e)[:150]))
                            continue
                        if not z:
                            self.segna('avvisi', nome, 'link %s non risolto dal canale: %s' % (y.server, y.url[:80]))
                            continue
                        y = z[0]
                    self.r['link'].append({'server': (y.server or 'directo').lower(), 'url': y.url, 'titolo': nome, 'canale': self.nome, 'password': y.password or ''})

    def dettaglio(self, x, tipo, dove):
        nome = pulito(x.fulltitle or x.title)[:50]
        lista = self.chiama(x, '%s > %s' % (dove, nome))
        v = {'tipo': tipo, 'titolo': nome, 'voci': len(lista or []), 'ok': bool(lista)}
        self.r['dettagli'].append(v)
        if not lista:
            return False
        if tipo == 'episodios':
            if lista and all(y.action == 'episodios' for y in lista if y.contentType == 'season' or y.action == 'episodios') and not [y for y in lista if y.action == 'findvideos']:
                st = [y for y in lista if y.action == 'episodios']
                lista = (self.chiama(st[0], '%s > %s > %s' % (dove, nome, pulito(st[0].title)[:30])) or []) if st else lista
            ep = [y for y in lista if y.contentType == 'episode' or y.action == 'findvideos']
            num = [(y.contentSeason, y.contentEpisodeNumber, y.contentLanguage) for y in ep if y.contentEpisodeNumber]
            v['voci'] = len(ep)
            if ep and len(num) < len(ep) * 0.5 and x.infoLabels['tmdb_id'] and self.nome not in ('la7', 'mediasetplay', 'raiplay'):
                self.segna('avvisi', dove, 'episodi senza numero: %d su %d (%s)' % (len(ep) - len(num), len(ep), nome))
            if len(set(num)) < len(num) * 0.7:
                self.segna('avvisi', dove, 'numeri di episodio ripetuti: %d diversi su %d (%s)' % (len(set(num)), len(num), nome))
            self.esame([y for y in lista if y.contentType == 'episode'][:40] and [], dove)
            if ep:
                # le cartelle uprot.net chiedono un captcha: si prova un episodio con un link normale
                liberi = [y for y in ep if 'uprot.net' not in str(y.other or '') + str(y.url or '') or 'stayonline' in str(y.other or '')]
                if not liberi:
                    v['uprot'] = True
                ep = liberi or ep
                srv = self.chiama(ep[0], '%s > %s > %s' % (dove, nome, pulito(ep[0].title)[:30]), ep[0].action or 'findvideos')
                self.raccogli(srv, nome)
                v['link'] = len([y for y in srv or [] if y.server or y.action == 'play'])
        else:
            if self.nome == 'animeunity' and x.contentType == 'episode':
                v['tmdb'] = str(lista[0].infoLabels['tmdb_id'] or '')
                if not v['tmdb']:
                    self.segna('avvisi', dove, 'episodio aperto ma non riconosciuto da TMDB: ' + nome)
            self.raccogli(lista, nome)
            v['link'] = len([y for y in lista if y.server or y.action == 'play'])
        v['ok'] = bool(v.get('link'))
        return v['ok']

    def ricerca(self, voce):
        # nella ricerca delle serie si cerca una serie, in quella dei film un film
        x = self.primi.get(voce.contentType) if voce.contentType in ('movie', 'tvshow') and self.primi else self.primo
        testo = nudo(re.sub(r'\(.*?\)|\[.*?\]| - .*', '', str(x.contentSerieName or x.contentTitle or x.fulltitle or x.title))) if x else 'amore'
        testo = ' '.join(testo.split()[:7]) or 'amore'
        intero = re.sub(r'\(.*?\)|\[.*?\]| - .*', '', pulito(x.contentSerieName or x.contentTitle or x.fulltitle or x.title)).strip().lower() if x else testo
        fissa = RICERCA_FISSA.get(self.nome)
        if fissa:
            x, testo, intero = None, fissa, fissa
        dove = 'Cerca "%s"' % testo
        del pagine[:], errori_log[:], finestre[:]
        try:
            lista = self.modulo.search(voce.clone(), intero) or self.modulo.search(voce.clone(), testo) or []
            if not lista and any(PROTETTO.search(p[2][:6000]) and p[1] in (403, 429, 503) for p in pagine):
                return self.segna('avvisi', dove, 'ricerca protetta: serve la verifica, qui non si fa')
        except Exception as e:
            return self.segna('errori', dove, '%s: %s' % (type(e).__name__, str(e)[:200]))
        for y in errori_log:
            if y.strip() and not LOG_NORMALE.search(y):
                self.segna_log(dove, 'nel log: ' + re.sub(r'\s+', ' ', y)[-420:])
        self.r['ricerca'] = {'testo': testo, 'voci': len(lista)}
        if not lista and fissa:
            self.segna('errori', dove, 'la ricerca non trova niente (risposte: %s)' % ', '.join(str(p[1]) for p in pagine[:4]))
        elif not lista and x:
            self.segna('avvisi' if self.r.get('protetto') or self.nome in SENZA_TMDB else 'errori', dove, 'la ricerca non trova un titolo preso dallo stesso canale (risposte: %s)' % ', '.join(str(p[1]) for p in pagine[:4]))
        elif x and max([somiglia(testo, y.fulltitle or y.title) for y in lista]) < 0.6:
            self.segna('avvisi', dove, 'la ricerca non mostra il titolo cercato: ' + '; '.join(pulito(y.title)[:35] for y in lista[:3]))
        d = self.esame(lista, dove)
        if self.nome == 'videosky' and lista:   # i video si trovano solo dalla ricerca: si aprono la pagina 2 e il primo video
            self.successiva(lista, dove, d)
            # lo sport non deve comparire: con "sinner" quasi tutti i video del sito sono sportivi
            from core import httptools
            sito = httptools.downloadpage(self.modulo.api_url + '/getVideoDataSearch?text=sinner&secure=0&page=0&count=20&total=1&ordby=m&sort=d').json.get('assets') or []
            sport = [str(v['asset_id']) for v in sito if 'sport' in (v.get('channel'), v.get('subchannel'))]
            mostrati = [y.url.split('id=')[-1] for y in self.modulo.search(voce.clone(), 'sinner') or [] if y.action == 'findvideos']
            if set(sport) & set(mostrati):
                self.segna('errori', dove, 'la ricerca mostra video sportivi: %d' % len(set(sport) & set(mostrati)))
            elif not sport:
                self.segna('avvisi', dove, 'il sito non indica piu i video sportivi: controllare il filtro')
            video = [y for y in self.modulo.search(voce.clone(), 'masterchef') or [] if y.action == 'findvideos']
            if not video or not self.dettaglio(video[0], 'findvideos', dove):
                self.segna('errori', dove, 'il video trovato non si apre')
            else:
                try:
                    ok, perche = prova_video.video_vero(self.r['link'][-1]['url'])[:2]
                except Exception as e:
                    ok, perche = False, type(e).__name__
                if not ok:
                    self.segna('errori', dove, 'il video trovato non parte: %s' % perche)

    def prova(self):
        inizio = time.time()
        try:
            self.modulo = __import__('channels.' + self.nome, fromlist=['x'])
            menu = self.modulo.mainlist(Item(channel=self.nome, action='mainlist'))
        except Exception:
            self.segna('errori', 'apertura', traceback.format_exc()[-400:])
            return self.r
        if not menu:
            self.segna('errori', 'apertura', 'menu principale vuoto')
        if not any(x.action == 'channel_config' for x in menu):
            self.segna('avvisi', 'apertura', 'manca "Configurazione canale"')
        dati = json.load(open(ADDON + 'channels/%s.json' % self.nome, encoding='utf8'))
        voci = [x for x in menu if x.action != 'search' and not NON_APRIRE.match(x.action or '') and (x.channel or self.nome) == self.nome]
        gruppo = ''
        limite = MENU_MAX.get(self.nome, 12)
        if len(voci) > limite:
            passo = len(voci) / float(limite)
            scelte = [voci[int(i * passo)] for i in range(limite)]
        else:
            scelte = voci
        self.r['saltati'] = len(voci) - len(scelte)
        for x in scelte:
            if self.muto >= 3:
                self.r['saltati'] += len(scelte) - scelte.index(x)
                self.segna('errori', 'sito', 'il sito non risponde: tre tentativi di fila a vuoto')
                break
            if time.time() > self.fine:
                self.r['saltati'] += len(scelte) - scelte.index(x)
                self.segna('avvisi', 'tempo', 'canale lento: controllo fermato dopo %d secondi' % TEMPO_CANALE)
                break
            self.apri(x, '%s (%s)' % (pulito(x.title).replace('\u2022', '').strip()[:35], 'serie' if x.contentType == 'tvshow' else 'film' if x.contentType == 'movie' else x.contentType))
        cerca = [x for x in menu if x.action == 'search']
        for x in cerca[:2]:
            self.ricerca(x)
        if dati.get('include_in_global_search', None) and not hasattr(self.modulo, 'search'):
            self.segna('errori', 'framework', 'dichiarato nella ricerca globale ma senza search')
        for cat in [s['id'].replace('include_in_newest_', '') for s in dati.get('settings', []) if s.get('id', '').startswith('include_in_newest_')]:
            if hasattr(self.modulo, 'newest') and time.time() < self.fine:
                del pagine[:], errori_log[:]
                try:
                    n = self.modulo.newest(cat) or []
                    if not n:
                        self.segna('avvisi', 'Novita ' + cat, 'nessun risultato')
                    self.r.setdefault('novita', {})[cat] = len(n)
                except Exception as e:
                    self.segna('errori', 'Novita ' + cat, '%s: %s' % (type(e).__name__, str(e)[:200]))
        for tipo in ('findvideos', 'episodios'):
            p = [x for x in self.r['dettagli'] if x['tipo'] == tipo]
            if p and all(x.get('uprot') for x in p):
                self.segna('avvisi', 'link', 'solo cartelle uprot.net (captcha) in %d titoli: %s' % (len(p), '; '.join(x['titolo'] for x in p)))
            elif p and not any(x['ok'] for x in p):
                self.segna('avvisi' if self.r.get('protetto') else 'errori', 'link', 'nessun link trovato in %d titoli: %s' % (len(p), '; '.join(x['titolo'] for x in p)))
        self.r['secondi'] = round(time.time() - inizio)
        return self.r


try:
    for nome in CANALI:
        c = Canale(nome)
        try:
            r = c.prova()
        except Exception:
            r = c.r
            r['errori'].append({'dove': 'controllo', 'cosa': 'errore dello script di controllo: ' + traceback.format_exc()[-500:]})
        if r.get('protetto'):
            # sito bloccato da qui: quello che segue non dice niente del canale
            r['avvisi'] = r['errori'] + r['avvisi']
            r['errori'] = []
        with open(os.path.join(USCITA, nome + '.tmp'), 'w', encoding='utf8') as f:
            json.dump(r, f, ensure_ascii=False, indent=1, default=str)
        os.replace(os.path.join(USCITA, nome + '.tmp'), os.path.join(USCITA, nome + '.json'))
        if xbmc.Monitor().abortRequested():
            break
finally:
    from core import script_ended
    script_ended()
