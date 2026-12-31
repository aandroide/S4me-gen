# -*- coding: utf-8 -*-
# Segue un link fino ai dati del video. Usato da dentro_kodi.py e dentro_server.py, dentro Kodi
import re
from core import httptools
from lib import requests


def scarica(url, testa, limite=65536):
    r = requests.get(url, headers=testa, timeout=12, stream=True, verify=False)
    dati = b''
    for pezzo in r.iter_content(16384):
        dati += pezzo
        if len(dati) >= limite:
            break
    r.close()
    return r.status_code, dati, r.headers.get('Content-Type', ''), r.url


def video_vero(url):
    # segue il link fino ai dati del video
    from urllib.parse import parse_qsl, urljoin
    url, _, coda = url.partition('|')
    testa = dict(parse_qsl(coda)) if coda else {}
    testa.setdefault('User-Agent', httptools.get_user_agent())
    if not url.startswith('http'):
        return None, 'indirizzo non web: ' + url[:60]
    for giro in range(3):
        codice, dati, tipo, url = scarica(url, testa, 400000 if giro < 2 else 65536)
        if codice not in (200, 206):
            return False, 'codice %s al passo %d' % (codice, giro + 1)
        testo = dati[:400000].decode('utf8', 'replace')
        if testo.lstrip('\ufeff \r\n').startswith('#EXTM3U'):
            righe = [x.strip() for x in testo.splitlines() if x.strip() and not x.startswith('#')]
            if not righe:
                return False, 'lista video vuota'
            url = urljoin(url, righe[0])
            continue
        if '<MPD' in testo[:2000]:
            return True, 'dash'
        if re.match(r'\s*<(?:!doctype|html)', testo[:200], re.I) or len(dati) < 1000:
            return False, 'al posto del video arriva: ' + re.sub(r'\s+', ' ', testo[:80])
        return True, 'hls' if giro else (tipo or 'file')
    return False, 'troppi passaggi'
