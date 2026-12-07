# -*- coding: utf-8 -*-
# ------------------------------------------------------------
# Canale per GuardaSerieX
# ------------------------------------------------------------

import re, sys, json, time, threading, traceback
import urllib.parse

from core import support, httptools
from platformcode import logger


# lettore dei dati incorporati nella pagina (aggiunto dal controllo dei canali)
import html as _html
import base64
import functools
import json
import re

TITOLO = ('titolo', 'title', 'name', 'nome', 'headline', 'label', 'canale')
LINK = ('pathname', 'url', 'href', 'link', 'permalink', 'path', 'streamingUrl')
IMMAGINE = ('imageUrl', 'image_url', 'thumbnailUrl', 'immagine_scena', 'immagine', 'image', 'img', 'thumbnail', 'thumb', 'poster', 'cover', 'immagine_programma',
            'immagine_cover', 'picture', 'scenaImage', 'coverImage', 'programmaImage')
TRAMA = ('excerpt', 'teaser', 'sinossi', 'plot', 'description', 'descrizione', 'abstract', 'occhiello', 'synopsis', 'summary', 'datePublished')
PROGRAMMA = ('propertyName', 'programma', 'program', 'show', 'serie', 'series')
ORARIO = ('ora', 'orario', 'time', 'start')
GRUPPO = ('data', 'date', 'day', 'giorno', 'stagione', 'season', 'nome', 'title', 'titolo', 'label')


# ---------------------------------------------------------------------------
# Parte copiata nel canale
# ---------------------------------------------------------------------------

def _testi(h):
    """Testi con dati JSON dentro la pagina: payload Next.js, __NEXT_DATA__, JSON-LD, script application/json."""
    out = []
    for m in re.finditer(r'self\.__next_f\.push\(\[\d+,\s*("(?:[^"\\]|\\.)*")\s*\]\)', h):
        try:
            out.append(json.loads(m.group(1)))
        except Exception:
            pass
    for m in re.finditer(r'<script[^>]*type="application/(?:ld\+)?json"[^>]*>(.*?)</script>', h, re.S):
        out.append(m.group(1))
    for m in re.finditer(r'<script[^>]*id="__NEXT_DATA__"[^>]*>(.*?)</script>', h, re.S):
        out.append(m.group(1))
    return out


def _oggetti(testo):
    """Tutti gli array e oggetti JSON che iniziano con [{ oppure {" dentro il testo (senza rileggere quelli annidati)."""
    dec = json.JSONDecoder()
    i, n, trovati = 0, len(testo), []
    rx = re.compile(r'\[\s*\{|\{\s*"')
    while i < n:
        m = rx.search(testo, i)
        if not m:
            break
        try:
            ob, fine = dec.raw_decode(testo, m.start())
            trovati.append(ob)
            i = fine
        except Exception:
            i = m.start() + 1
    return trovati


def _scegli(d, chiavi):
    for k in chiavi:
        v = d.get(k)
        if isinstance(v, dict):
            v = v.get('url') or v.get('contentUrl') or v.get('src')
        if isinstance(v, list) and v:
            v = v[0].get('url') if isinstance(v[0], dict) else v[0]
        if isinstance(v, str) and v.strip():
            return k, v.strip()
    return None, ''


def _liste(ob, uscita, profondita=0):
    """Liste di almeno 3 dizionari, anche annidate."""
    if profondita > 12:
        return
    if isinstance(ob, list):
        dizionari = [x for x in ob if isinstance(x, dict)]
        navigazione = sum(1 for x in dizionari if str(x.get('@type', '')) in ('SiteNavigationElement', 'WPHeader', 'WPFooter'))
        if len(dizionari) >= 3 and navigazione < 0.5 * len(dizionari):
            uscita.append(dizionari)
        for x in ob:
            _liste(x, uscita, profondita + 1)
    elif isinstance(ob, dict):
        for v in ob.values():
            if isinstance(v, (list, dict)):
                _liste(v, uscita, profondita + 1)


def _spacchetta(d):
    """JSON-LD: ListItem con item dentro, o record con workFeatured."""
    if isinstance(d.get('item'), dict):
        return dict(d['item'])
    return d


def _etichetta(p, percorso):
    """Valore scalare di un campo del gruppo; il percorso puo essere annidato, per esempio '@attributes.data'."""
    v = p
    for k in percorso.split('.'):
        v = v.get(k) if isinstance(v, dict) else None
    return v if isinstance(v, (str, int)) else None


def _record(d, firma):
    d = _spacchetta(d)
    kt = firma['titolo']
    kl = firma['link']
    t = d.get(kt)
    u = d.get(kl)
    if isinstance(u, dict):
        u = u.get('url') or u.get('@id')
    if not isinstance(t, str) or not isinstance(u, str) or not t.strip() or not u.strip():
        return None
    r = {'titolo': _html.unescape(t).strip(), 'url': u.strip()}
    for nome in ('immagine', 'trama', 'orario'):
        k = firma.get(nome)
        r[nome] = _scegli(d, (k,))[1] if k else ''
    r['programma'] = _scegli(d, PROGRAMMA)[1]
    if re.match(r'\d{4}-\d{2}-\d{2}T', r['trama']):
        r['trama'] = r['trama'][:10]
    if r['trama']:
        r['trama'] = _html.unescape(re.sub(r'<[^>]+>', '', r['trama'])).replace('\xa0', ' ').strip()
    return r


def _trova(h, firma):
    """Applica la firma (nomi dei campi) alla pagina e restituisce [(etichetta_gruppo, [record])]. Senza gruppo: etichetta ''."""
    migliore = []
    for testo in _testi(h):
        for ob in _oggetti(testo):
            liste = []
            _liste(ob, liste)
            for lista in liste:
                if firma.get('gruppo'):
                    gruppi = []
                    for p in lista:
                        figli = p.get(firma['figli'])
                        if isinstance(figli, list):
                            rec = [x for x in (_record(f, firma) for f in figli if isinstance(f, dict)) if x]
                            if rec:
                                gruppi.append((str(_etichetta(p, firma['gruppo'])), rec))
                    if sum(len(r) for _, r in gruppi) > sum(len(r) for _, r in migliore):
                        migliore = gruppi
                else:
                    rec = [x for x in (_record(d, firma) for d in lista) if x]
                    if firma.get('immagine') and sum(1 for x in rec if x['immagine']) < 0.5 * len(rec):
                        continue  # stessi nomi dei campi ma senza immagini: menu, piede della pagina, link
                    if len(rec) > sum(len(r) for _, r in migliore):
                        migliore = [('', rec)]
    return migliore


def _trova_tutte(h, firma):
    """Come _trova, ma tutte le liste che hanno quei campi, non solo la piu grande (carosello diviso in piu liste)."""
    out = []
    for testo in _testi(h):
        for ob in _oggetti(testo):
            liste = []
            _liste(ob, liste)
            for lista in liste:
                rec = [x for x in (_record(d, firma) for d in lista) if x]
                if len(rec) >= 3 and (not firma.get('immagine') or sum(1 for x in rec if x['immagine']) >= 0.5 * len(rec)):
                    out.append(rec)
    return out


def _unisci(base, u):
    if u.startswith('http'):
        return u
    if u.startswith('//'):
        return 'https:' + u
    return base.rstrip('/') + '/' + u.lstrip('/')


# ---------------------------------------------------------------------------
# Riconoscimento della lista in una pagina (copiato anche nel canale)
# ---------------------------------------------------------------------------

def _riconosci(dizionari, soglia=0.7):
    """Firma dei campi se la lista sembra un elenco di contenuti, altrimenti None."""
    dizionari = [_spacchetta(d) for d in dizionari]
    campioni = dizionari[:400]
    firma = None
    for kt in TITOLO:
        for kl in LINK:
            buoni = 0
            for d in campioni:
                t, u = d.get(kt), d.get(kl)
                if isinstance(u, dict):
                    u = u.get('url') or u.get('@id')
                if isinstance(t, str) and t.strip() and isinstance(u, str) and (u.startswith('/') or u.startswith('http')):
                    buoni += 1
            if buoni >= max(3, int(soglia * len(campioni))):
                if not firma or buoni > firma['buoni']:
                    firma = {'titolo': kt, 'link': kl, 'buoni': buoni}
    if not firma:
        return None
    for nome, chiavi in (('immagine', IMMAGINE), ('trama', TRAMA), ('orario', ORARIO)):
        conteggio = {}
        for d in campioni:
            k, v = _scegli(d, chiavi)
            if k:
                conteggio[k] = conteggio.get(k, 0) + 1
        if conteggio:
            k = max(conteggio, key=conteggio.get)
            if conteggio[k] >= 0.5 * firma['buoni']:
                firma[nome] = k
    return firma


def rileva(h):
    """Cerca nella pagina la migliore lista di contenuti. Restituisce {'firma':..., 'gruppi': [...], 'n': totale} o None."""
    migliore = None
    for testo in _testi(h):
        for ob in _oggetti(testo):
            liste = []
            _liste(ob, liste)
            for lista in liste:
                # elenco di gruppi (per esempio giorni) che contengono i contenuti
                figli = {}
                for p in lista:
                    for k, v in p.items():
                        if isinstance(v, list) and len([x for x in v if isinstance(x, dict)]) >= 1:
                            figli.setdefault(k, []).extend(x for x in v if isinstance(x, dict))
                for k, lf in figli.items():
                    if len(lf) < 3 or len(lista) < 2:
                        continue
                    firma = _riconosci(lf, 0.1)
                    if not firma:
                        continue
                    percorsi = list(GRUPPO)
                    for k2 in (lista[0] if lista else {}):
                        if isinstance(lista[0][k2], dict):
                            percorsi += ['%s.%s' % (k2, g2) for g2 in GRUPPO]
                    for g in percorsi:
                        if sum(1 for p in lista if _etichetta(p, g) not in (None, '')) >= 0.8 * len(lista):
                            firma2 = dict(firma, gruppo=g, figli=k)
                            gruppi = _trova(h, firma2)
                            n = sum(len(r) for _, r in gruppi)
                            if n >= 3 and len(gruppi) >= 2 and (not migliore or (bool(firma2.get('immagine')), n, len(firma2)) > (bool(migliore['firma'].get('immagine')), migliore['n'], len(migliore['firma']))):
                                migliore = {'firma': firma2, 'gruppi': gruppi, 'n': n}
                            break
                firma = _riconosci(lista)
                if firma:
                    gruppi = _trova(h, firma)
                    n = sum(len(r) for _, r in gruppi)
                    # a parita di elementi, una lista con gruppi vale di piu: gia gestita sopra
                    if n >= 3 and (not migliore or (not migliore['firma'].get('gruppo') and (bool(firma.get('immagine')), n, len(firma)) > (bool(migliore['firma'].get('immagine')), migliore['n'], len(migliore['firma'])))):
                        migliore = {'firma': firma, 'gruppi': gruppi, 'n': n}
    return migliore


def rileva_tutte(h, minimo=3):
    """Tutte le liste di contenuti della pagina (non solo la migliore): [{'firma':..., 'record': [...]}]."""
    out = []
    for testo in _testi(h):
        for ob in _oggetti(testo):
            liste = []
            _liste(ob, liste)
            for lista in liste:
                firma = _riconosci(lista)
                if not firma:
                    continue
                rec = [x for x in (_record(d, firma) for d in lista) if x]
                if len(rec) >= minimo and not any(o['firma'] == firma and [x['url'] for x in o['record']] == [x['url'] for x in rec] for o in out):
                    out.append({'firma': firma, 'record': rec})
    return out


def rileva_json(ob):
    """Come rileva, ma su una risposta JSON gia letta (per esempio la ricerca del sito)."""
    return rileva('<script type="application/json">' + json.dumps(ob) + '</script>')


def canali_fratelli(h, percorso):
    """Pagine sorelle di una pagina del tipo /sezione/nome (per esempio le dirette o le guide dei canali) nominate nella pagina:
    [(titolo, percorso)]. Il titolo e il nome del canale se la pagina lo indica, altrimenti l'ultimo pezzo dell'indirizzo."""
    parti = [x for x in percorso.split('/') if x]
    if len(parti) != 2:
        return []
    testo = h.replace('\\"', '"').replace('\\/', '/')
    trovati = []
    for m in re.finditer(r'["\'(=]/%s/([A-Za-z0-9_\-]+)["\')> ?#]' % re.escape(parti[0]), testo):
        p = '/%s/%s' % (parti[0], m.group(1))
        if p not in [x[1] for x in trovati]:
            nome = ''
            for n in re.finditer(r'"(?:canale|name|title|titolo)":"([^"]{2,40})"[^{}]{0,80}"[A-Za-z]+":"%s"' % re.escape(p), testo):
                nome = n.group(1)
            if not nome:
                nome = m.group(1).replace('-', ' ')
            if nome.isupper():
                nome = nome.title()
            trovati.append((nome, p))
    return trovati if len(trovati) >= 2 and percorso.rstrip('/') in [x[1] for x in trovati] else []

host = 'https://guardaseriex.cyou'
if host.endswith('/'):
    host = host[:-1]

headers = [['Referer', host]]

TOKEN_CACHE = {}
PAIRS_CACHE = {}
FETCH_TIMEOUT = 45
MAX_SEASON = 30

ALT_HOST = 'https://altadefinizionex.live'


@support.menu
def mainlist(item):
    tvshow = ['/serietv-streaming/page/1/',
              ('Generi', ['/serietv-streaming/page/1/', 'genres', 'genres'])]
    return locals()


@support.scrape
def genres(item):
    action = 'peliculas'
    blacklist = ['Netflix', 'In Arrivo']
    patronBlock = r'>Genere</span>(?P<block>.*?)</ul>'
    patronMenu = r'<a class="dropdown-item" href="(?P<url>[^"]+)"[^>]*>(?P<title>[^<]+)</a>'

    def itemlistHook(itemlist):
        out = []
        for it in itemlist:
            slug = (it.url or '').rstrip('/').rsplit('/', 1)[-1].lower()
            if slug in ('netflix-gratis', 'coming-soon'):
                continue
            out.append(it)
        return out

    return locals()


def peliculas(item):
    itemlist = []
    h = httptools.downloadpage(item.url).data
    for etichetta, elenco in _trova(h, {'titolo': 'title', 'link': 'href', 'buoni': 60, 'immagine': 'poster'}):
        for r in elenco:
            titolo = r['titolo']
            itemlist.append(item.clone(title=support.typo(titolo, 'bold'), fulltitle=r['titolo'], show=r['titolo'],
                                       url=_unisci(host, r['url']), thumbnail=_unisci(host, r['immagine']) if r['immagine'] else '',
                                       fanart=_unisci(host, r['immagine']) if r['immagine'] else '', plot=r['trama'],
                                       action='findvideos', forcethumb=True))
    return itemlist

def search(item, text):
    logger.info(text)
    item.contentType = 'tvshow'
    item.url = host + "/index.php?do=search&subaction=search&story=" + text
    try:
        item.args = 'search'
        return peliculas(item)
    except:
        for line in sys.exc_info():
            logger.error("%s" % line)
    return []


def _get_data(item):
    try:
        res = httptools.downloadpage(item.url, headers=headers, cloudscraper=True)
        data = res.data or ''
        logger.info('GET {} -> {} bytes'.format(item.url, len(data)))
        return data
    except Exception:
        logger.error('downloadpage EXCEPTION su ' + str(item.url))
        logger.error(traceback.format_exc())
        return ''


def _fetch_with_timeout(url, seconds=FETCH_TIMEOUT):
    result = {}
    t0 = time.time()

    def worker():
        try:
            result['data'] = httptools.downloadpage(
                url, headers=headers, cloudscraper=True).data or ''
        except Exception:
            logger.error('fetch EXCEPTION su ' + url)
            result['data'] = ''
        result['done'] = True

    th = threading.Thread(target=worker, daemon=True)
    th.start()
    th.join(seconds)

    if not result.get('done'):
        logger.error('fetch TIMEOUT ({}s) su {}'.format(seconds, url))
        return ''
    data = result.get('data', '')
    logger.info('GET {} -> {} bytes in {:.1f}s'.format(url, len(data), time.time() - t0))
    return data


def _get_embed(url):
    result = {}

    def worker():
        try:
            from servers import vidxgo as srv_v
            result['page'] = srv_v.get_embed_page(url, referer=host + '/') or ''
        except Exception:
            logger.error('get_embed_page EXCEPTION su ' + url)
            logger.error(traceback.format_exc())
            result['page'] = ''
        result['done'] = True

    th = threading.Thread(target=worker, daemon=True)
    th.start()
    th.join(FETCH_TIMEOUT)
    if not result.get('done'):
        logger.error('get_embed_page TIMEOUT ({}s) su {}'.format(FETCH_TIMEOUT, url))
        return ''
    page = result.get('page', '')
    if page:
        logger.info('get_embed_page OK: {} bytes'.format(len(page)))
    return page


def _token_from_data(item, data):
    token = TOKEN_CACHE.get(item.url)
    if token:
        return token

    token = None
    m = re.search(r'<meta\s+name="keywords"\s+content="[^"]*?(tt\d+)"', data)
    if m:
        token = m.group(1)[2:]
    else:
        m = re.search(r'themoviedb\.org/(?:movie|tv)/(\d+)', data)
        if m:
            token = 'tm' + m.group(1)
        else:
            m = re.search(r'(tt\d+)', data)
            if m:
                token = m.group(1)[2:]

    if token:
        TOKEN_CACHE[item.url] = token
    logger.info('token estratto: {}'.format(token))
    return token


TMDB_API = 'https://api.themoviedb.org/3'
TMDB_KEY = 'a1ab8b8669da03637a4b98fa39c39228'
TMDB_LANG = 'it'

TMDB_ID_CACHE = {}
SEASON_TITLES = {}


def _tmdb_id_from_token(token):
    if token in TMDB_ID_CACHE:
        return TMDB_ID_CACHE[token]
    tmdb_id = False
    try:
        if token.startswith('tm'):
            tmdb_id = int(token[2:])
        else:
            url = '%s/find/tt%s?api_key=%s&external_source=imdb_id&language=%s' % (
                TMDB_API, token, TMDB_KEY, TMDB_LANG)
            j = json.loads(httptools.downloadpage(url).data or '{}')
            if j.get('tv_results'):
                tmdb_id = j['tv_results'][0]['id']
    except Exception:
        logger.error(traceback.format_exc())
    TMDB_ID_CACHE[token] = tmdb_id
    logger.info('tmdb id per token %s -> %s' % (token, tmdb_id))
    return tmdb_id


def _season_titles(tmdb_id, s):
    key = (tmdb_id, s)
    if key in SEASON_TITLES:
        return SEASON_TITLES[key]
    out = {}
    try:
        url = '%s/tv/%d/season/%d?api_key=%s&language=%s' % (
            TMDB_API, tmdb_id, s, TMDB_KEY, TMDB_LANG)
        for ep in json.loads(httptools.downloadpage(url).data or '{}').get('episodes', []):
            n, name = ep.get('episode_number'), (ep.get('name') or '').strip()
            if n is not None and name and not re.match(r'^(episodio|episode)\s*\d+$', name, re.I):
                out[int(n)] = name
    except Exception:
        logger.error(traceback.format_exc())
    SEASON_TITLES[key] = out
    return out


def _episode_titles(token, pairs):
    titles = {}
    tmdb_id = _tmdb_id_from_token(token)
    if not tmdb_id:
        return titles
    for s in sorted({s for s, _ in pairs}):
        for n, name in _season_titles(tmdb_id, s).items():
            titles[(s, n)] = name
    logger.info('titoli TMDB: {} su {} episodi'.format(len(titles), len(pairs)))
    return titles


def _pairs_from_html(data):
    pairs = {(int(a), int(b)) for a, b in
             re.findall(r'data-episode="(\d+)-(\d+)"', data)}
    if pairs:
        return sorted(pairs)

    seasons = sorted({int(x) for x in
                      re.findall(r'Stagione\s*(?:<!--[^>]*-->\s*)?(\d+)', data)})
    eps = sorted({int(x) for x in
                  re.findall(r'Episodio\s*(?:<!--[^>]*-->\s*)?(\d+)', data)})
    if seasons and eps and len(seasons) <= 30 and len(eps) <= 100:
        return [(s, e) for s in seasons for e in eps]
    return []


def _parse_page_pairs(page, token, quiet=False):
    pairs = set()
    for s, eps_s in re.findall(r'"season"\s*:\s*(\d+)\s*,\s*"episodes"\s*:\s*\[([^\]]*)\]', page):
        pairs.update((int(s), int(e)) for e in re.findall(r'\d+', eps_s))
    if not pairs:
        pairs = {(int(a), int(b)) for a, b in
                 re.findall(r'"season"\s*:\s*(\d+)\s*,\s*"episode"\s*:\s*(\d+)', page)}
    if not pairs:
        pairs = {(int(a), int(b)) for a, b in
                 re.findall(r'/' + re.escape(token) + r'/(\d+)/(\d+)', page)}
    if not pairs:
        pairs = set(_pairs_from_html(page))
    if not pairs:
        m = re.search(
            r'\{"\d{1,2}"\s*:\s*\[[\d\s,]+\](?:\s*,\s*"\d{1,2}"\s*:\s*\[[\d\s,]+\])*\}',
            page)
        if m:
            try:
                obj = json.loads(m.group(0))
                for s, eps in obj.items():
                    pairs.update((int(s), int(e)) for e in eps)
            except Exception:
                pass

    if pairs:
        return sorted(pairs)

    if not quiet:
        logger.error('pagina player: formato episodi non riconosciuto, excerpt:')
        mm = re.search(r'season|episode', page, re.I)
        start = max(0, mm.start() - 200) if mm else 0
        logger.error(page[start:start + 2000].replace('\n', ' '))
    return []


def _pairs_via_server(token):
    page = _get_embed('https://v.vidxgo.co/' + token)
    if not page:
        return []
    if 'Access Denied' in page[:3000]:
        logger.error('server: pagina embed -> 403 applicativo')
        return []

    pairs = set(_parse_page_pairs(page, token))
    seasons = sorted({s for s, _ in pairs})
    logger.info('parse pagina 1: {} episodi, stagioni {}'.format(len(pairs), seasons))

    if seasons and seasons[0] >= 1 and seasons[-1] < MAX_SEASON:
        s = seasons[-1]
        while s < MAX_SEASON:
            s += 1
            p2 = _get_embed('https://v.vidxgo.co/%s/%d/1' % (token, s))
            if not p2 or 'Access Denied' in p2[:3000]:
                break
            if ('/%s/%d/' % (token, s)) not in p2:
                logger.info('discovery: stagione {} assente, mi fermo'.format(s))
                break
            new = {(ps, pe) for ps, pe in
                   _parse_page_pairs(p2, token, quiet=True) if ps == s}
            if not new:
                break
            logger.info('discovery: stagione {} -> {} episodi'.format(s, len(new)))
            pairs |= new

    out = sorted(pairs)
    logger.info('PIANO A: {} episodi, {} stagioni'.format(
        len(out), len({s for s, _ in out})))
    return out


def _pairs_from_altadefinizione(title):
    try:
        queries = []
        for q in (title.strip(), title.split('(')[0].strip()):
            if q and q not in queries:
                queries.append(q)
        for q in queries:
            sdata = _fetch_with_timeout(ALT_HOST + '/archivio?search=' +
                                        urllib.parse.quote(q) + '&f=tvshow&page=1')
            m = re.search(r'href="(/serie-tv/[^"]+-streaming\.html)"', sdata or '')
            if not m:
                logger.info('piano B: nessun risultato per "{}"'.format(q))
                continue
            ddata = _fetch_with_timeout(ALT_HOST + m.group(1))
            pairs = {(int(a), int(b)) for a, b in
                     re.findall(r'data-episode="(\d+)-(\d+)"', ddata or '')}
            if pairs:
                tm = re.search(r'v\.vidxgo\.co/(\d+)', ddata)
                logger.info('piano B: {} episodi (token {})'.format(
                    len(pairs), tm and tm.group(1)))
                return sorted(pairs), (tm.group(1) if tm else None)
    except Exception:
        logger.error(traceback.format_exc())
    return [], None


def _pairs_from_player(token):
    data = _fetch_with_timeout('https://v.vidxgo.co/' + token)
    if not data:
        return []
    return _parse_page_pairs(data, token)


def episodios(item):
    logger.info('episodios INIZIO url={}'.format(item.url))

    data = _get_data(item)
    token = _token_from_data(item, data)
    if not token:
        return []

    if token in PAIRS_CACHE:
        pairs = PAIRS_CACHE[token]
        logger.info('episodi da cache: {} coppie'.format(len(pairs)))
    else:
        pairs = _pairs_from_html(data)

        if not pairs:
            logger.info('tier 2: PIANO A (get_embed_page + discovery)')
            pairs = _pairs_via_server(token)

        if not pairs:
            logger.info('tier 3: piano B altadefinizionex')
            alt_pairs, alt_token = _pairs_from_altadefinizione(
                item.contentTitle or item.fulltitle or item.title)
            if alt_pairs:
                pairs = alt_pairs
                if alt_token:
                    token = alt_token

        if not pairs:
            logger.info('tier 4: fetch diretto player (bypass CF)')
            pairs = _pairs_from_player(token)

        if pairs:
            PAIRS_CACHE[token] = pairs

    if not pairs:
        logger.error('episodios: nessun episodio (sito+server+gemello+player)')
        return []

    try:
        titles = _episode_titles(token, pairs)
    except Exception:
        logger.error(traceback.format_exc())
        titles = {}

    itemlist = []
    for s, e in pairs:
        it = item.clone(action='findvideos')
        it.contentType = 'episode'
        it.contentSeason = s
        it.contentEpisode = e
        it.contentTitle = item.contentTitle or item.fulltitle
        it.vidxgo_token = token
        it.title = '%dx%02d' % (s, e)
        t = titles.get((s, e))
        if t:
            it.title += ' - ' + t
        itemlist.append(it)

    cl = item.clone(action='addToLibrary')
    cl.contentType = 'tvshow'
    cl.contentTitle = item.contentTitle or item.fulltitle
    cl.fulltitle = cl.contentTitle
    cl.show = cl.contentTitle
    cl.from_action = 'episodios'
    cl.title = '[B][COLOR cyan]Aggiungi alla Videoteca[/COLOR][/B]'
    itemlist.append(cl)

    logger.info('episodios FINE ({} episodi)'.format(len(itemlist) - 1))
    return itemlist


def findvideos(item):
    logger.info('findvideos s={} e={} token={}'.format(
        getattr(item, 'contentSeason', None),
        getattr(item, 'contentEpisode', None),
        getattr(item, 'vidxgo_token', None)))

    token = getattr(item, 'vidxgo_token', None)
    if not token:
        token = _token_from_data(item, _get_data(item))
    if not token:
        return []

    s = int(getattr(item, 'contentSeason', 0) or 0)
    e = int(getattr(item, 'contentEpisode', 0) or 0)

    if s and e:
        it = item.clone(action='play', server='vidxgo',
                        url='https://v.vidxgo.co/%s/%d/%d' % (token, s, e))
        it.contentTitle = item.contentTitle or item.fulltitle
        return support.server(item, itemlist=[it])

    pairs = _pairs_via_server(token)
    if pairs:
        itemlist = []
        for ps, pe in pairs:
            it = item.clone(action='play', server='vidxgo',
                            url='https://v.vidxgo.co/%s/%d/%d' % (token, ps, pe))
            it.contentSeason = ps
            it.contentEpisode = pe
            it.contentTitle = item.contentTitle or item.fulltitle
            it.title = '%dx%02d' % (ps, pe)
            itemlist.append(it)
        return itemlist

    it = item.clone(action='play', url='https://v.vidxgo.co/' + token)
    it.contentTitle = item.contentTitle or item.fulltitle
    logger.info('findvideos: play token nudo (token {})'.format(token))
    return support.server(item, itemlist=[it])


def addToLibrary(item):
    from core import videolibrarytools
    return videolibrarytools.add_to_videolibrary(item, sys.modules[__name__])