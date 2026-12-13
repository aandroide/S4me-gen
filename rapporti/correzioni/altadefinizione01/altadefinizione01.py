# -*- coding: utf-8 -*-
# ------------------------------------------------------------
# Canale per altadefinizione01
# ------------------------------------------------------------

from core import scrapertools, httptools, support
from core.item import Item
from platformcode import config, logger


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

host = config.get_channel_url()
headers = [['Referer', host]]


@support.menu
def mainlist(item):
    menu = [
        ('Tutti', ['/lastnews/', 'peliculas', '', 'undefined']),
        ('Al Cinema {submenu}', ['/cinema/', 'peliculas', '', 'undefined']),
        ('Ultimi Aggiornati-Aggiunti {submenu}', ['', 'peliculas', 'update']),
        ('Generi {submenu}', ['', 'genres', 'genres', 'undefined']),
        ('Lettera {submenu}', ['/catalog/a', 'genres', 'orderalf', 'undefined']),
        ('Anni {submenu}', ['', 'genres', 'years', 'undefined']),
        ('Sub-ITA {submenu}', ['/sub-ita/', 'peliculas', '', 'undefined']),
        ('Serie TV', ['/serie-tv/', 'peliculas', '', 'tvshow']),
    ]
    search = ''
    return locals()


def peliculas(item):
    itemlist = []
    h = httptools.downloadpage(item.url).data
    for etichetta, elenco in _trova(h, {'titolo': 'title', 'link': 'href', 'buoni': 48, 'immagine': 'poster'}):
        for r in elenco:
            titolo = r['titolo']
            itemlist.append(item.clone(title=support.typo(titolo, 'bold'), fulltitle=r['titolo'], show=r['titolo'],
                                       url=_unisci(host, r['url']), thumbnail=_unisci(host, r['immagine']) if r['immagine'] else '',
                                       fanart=_unisci(host, r['immagine']) if r['immagine'] else '', plot=r['trama'],
                                       action='check', forcethumb=True))
    return itemlist

def search(item, text):
    support.info(item, text)
    item.text = text
    try:
        return peliculas(item)
    except:
        import sys
        from core.support import info
        for line in sys.exc_info():
            info("%s" % line)
    return []


@support.scrape
def genres(item):
    support.info('genres', item)
    action = "peliculas"
    blacklist = ['Altadefinizione01']

    if item.args == 'genres':
        patronBlock = r'<ul class="kategori_list">(?P<block>.*?)<div class="tab-pane fade" id="wtab2">'
        patronMenu = '<li><a href="(?P<url>[^"]+)">(?P<title>.*?)</a>'
    elif item.args == 'years':
        patronBlock = r'<ul class="anno_list">(?P<block>.*?)</li> </ul> </div>'
        patronMenu = '<li><a href="(?P<url>[^"]+)">(?P<title>.*?)</a>'
    elif item.args == 'orderalf':
        patronBlock = r'<div class="movies-letter">(?P<block>.*?)<div class="clearfix">'
        patronMenu = '<a title=.*?href="(?P<url>[^"]+)"><span>(?P<title>.*?)</span>'

    return locals()


def episodios(item):
    support.info('episodios', item)

    item.duration = ''
    if hasattr(item, 'infoLabels') and isinstance(item.infoLabels, dict):
        item.infoLabels.pop('duration', None)

    data = item.data if hasattr(item, 'data') and item.data else httptools.downloadpage(item.url).data

    imdb_id = None
    match = support.match(data, patron=r'<p id="imdb">(tt\d+)</p>').match
    if match:
        imdb_id = match
    if not imdb_id:
        match = support.match(data, patron=r"var imdb = '(tt\d+)'").match
        if match:
            imdb_id = match

    if not imdb_id:
        support.info('IMDB ID non trovato per la serie!')
        return []

    support.info(f'IMDB ID serie: {imdb_id}')

    max_seasons = 12
    max_episodes = 24

    itemlist = []
    for season in range(1, max_seasons + 1):
        for episode in range(1, max_episodes + 1):
            new_item = item.clone()
            new_item.action = 'findvideos'
            new_item.contentType = 'episode'
            new_item.season = season
            new_item.episode = episode
            new_item.contentSeason = season
            new_item.contentEpisodeNumber = episode
            new_item.title = f"{season}x{episode:02d}"
            new_item.contentSerieName = item.fulltitle if item.fulltitle else item.title
            new_item.thumbnail = item.thumbnail
            new_item.contentThumbnail = item.thumbnail
            new_item.fanart = item.fanart
            new_item.contentFanart = item.fanart
            new_item.imdb_id = imdb_id
            new_item.url = f"https://vixsrc.to/tv/{imdb_id}/{season}/{episode}?lang=it"

            new_item.duration = ''
            if hasattr(new_item, 'infoLabels') and isinstance(new_item.infoLabels, dict):
                new_item.infoLabels.pop('duration', None)

            itemlist.append(new_item)

    support.info(f'Generati {len(itemlist)} episodi (12x24)')

    support.check_trakt(itemlist)

    support.videolibrary(itemlist, item)

    return itemlist


def check(item):
    support.info('CHECK chiamata per:', item)
    item.data = httptools.downloadpage(item.url).data

    is_tvshow = False
    if 'show_id' in item.data:
        is_tvshow = True
    elif 'Serie TV' in item.data and 'Durata episodio' in item.data:
        is_tvshow = True
    elif 'vixsrc.to/tv/' in item.data:
        is_tvshow = True

    if is_tvshow:
        item.contentType = 'tvshow'
        support.info('Rilevata serie TV, chiamando episodios')
        return episodios(item)
    else:
        item.contentType = 'movie'
        support.info('Rilevato film, chiamando findvideos')
        return findvideos(item)


def newest(categoria):
    support.info(categoria)
    itemlist = []
    item = Item()
    try:
        if categoria == "peliculas":
            item.url = host
            item.action = "peliculas"
            item.contentType = 'movie'
            itemlist = peliculas(item)
            if itemlist and itemlist[-1].action == "peliculas":
                itemlist.pop()
    except:
        import sys
        for line in sys.exc_info():
            logger.error("{0}".format(line))
        return []
    return itemlist


def findvideos(item):
    support.info('findvideos', item)

    urls = []

    if 'vixsrc.to' in item.url:
        urls.append(item.url)
        return support.server(item, urls)

    data = item.data if hasattr(item, 'data') and item.data else httptools.downloadpage(item.url).data

    imdb_id = None
    match = support.match(data, patron=r'<p id="imdb">(tt\d+)</p>').match
    if match:
        imdb_id = match
    if not imdb_id:
        match = support.match(data, patron=r"var imdb = '(tt\d+)'").match
        if match:
            imdb_id = match
    if not imdb_id:
        match = support.match(data, patron=r'itemprop="imdb"[^>]*content="(tt\d+)"').match
        if match:
            imdb_id = match

    if not imdb_id:
        support.info('IMDB ID non trovato!')
        return []

    support.info(f'IMDB ID trovato: {imdb_id}')

    if item.contentType == 'episode' or (hasattr(item, 'season') and item.season):
        season = getattr(item, 'season', 1) or 1
        episode = getattr(item, 'episode', 1) or 1
        url = f"https://vixsrc.to/tv/{imdb_id}/{season}/{episode}?lang=it"
    else:
        url = f"https://vixsrc.to/movie/{imdb_id}?lang=it"

    urls.append(url)
    support.info(f'URL generati: {urls}')
    return support.server(item, urls)