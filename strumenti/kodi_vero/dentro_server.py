# -*- coding: utf-8 -*-
# Gira dentro Kodi: risolve i link dei server trovati nei canali e scarica i primi byte del video.
# RunScript(dentro_server.py, cartella)   legge cartella/link.json, scrive cartella/_server.json
import sys, os, json, re, time, threading, traceback
from concurrent import futures

ADDON = 'special://home/addons/plugin.video.s4me/'
import xbmc, xbmcvfs
xbmc.translatePath = xbmcvfs.translatePath
xbmc.validatePath = xbmcvfs.validatePath
xbmc.makeLegalFilename = xbmcvfs.makeLegalFilename
ADDON = xbmcvfs.translatePath(ADDON)
USCITA = sys.argv[1]
sys.argv = ['plugin://plugin.video.s4me/', '-1', '']
sys.path[:0] = [ADDON, os.path.join(ADDON, 'lib')]
from core import s4me_assistant
s4me_assistant.is_enabled = lambda *a, **k: False    # niente verifiche dei siti protetti
from core import servertools, httptools
from platformcode import platformtools, logger
for nome, risposta in (('dialog_ok', True), ('dialog_yesno', False), ('dialog_select', -1), ('dialog_input', None), ('dialog_numeric', None),
                       ('dialog_notification', None), ('show_channel_settings', None), ('show_recaptcha', None), ('dialog_textviewer', None)):
    if hasattr(platformtools, nome):
        setattr(platformtools, nome, (lambda r: lambda *a, **k: r)(risposta))
httptools.HTTPTOOLS_DEFAULT_DOWNLOAD_TIMEOUT = 12
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from prova_video import video_vero
locale_ = threading.local()
_errore = logger.error


def errore(*a):
    if not hasattr(locale_, 'e'):
        locale_.e = []
    locale_.e.append(' '.join(str(x) for x in a)[-500:])
    _errore(*a)


logger.error = errore


def prova(server, v):
    locale_.e = []
    r = {'server': server, 'canale': v['canale'], 'titolo': v['titolo'], 'url': v['url'], 'ok': False, 'perche': ''}
    if v.get('subito'):
        # le dirette Rai e Sky scadono dopo pochi minuti: sono gia' state provate appena trovate
        r.update(ok=v['subito'][0], perche=v['subito'][1], qualita=1, log=[], secondi=0)
        return r
    t = time.time()
    try:
        url, esiste, messaggio = servertools.resolve_video_urls_for_playing('directo' if server.startswith('diretto') else server, v['url'], v.get('password', ''))
        if not esiste or not url:
            r['perche'] = 'nessun indirizzo: ' + re.sub(r'\[[^\]]*\]|<br/>', ' ', str(messaggio))[:200]
        else:
            r['qualita'] = len(url)
            for u in reversed(url):
                r['ok'], r['perche'] = video_vero(u[1] if isinstance(u[1], str) else str(u[1]))
                if r['ok'] is not False:
                    break
    except Exception as e:
        x = [q for q in traceback.extract_tb(sys.exc_info()[2]) if 'plugin.video.s4me' in q[0]]
        r['perche'] = '%s: %s %s' % (type(e).__name__, str(e)[:160], '(%s:%s)' % (os.path.basename(x[-1][0]), x[-1][1]) if x else '')
    r['log'] = [re.sub(r'\s+', ' ', q)[-300:] for q in locale_.e][:3]
    r['secondi'] = round(time.time() - t, 1)
    return r


def un_server(server, voci):
    # link dello stesso server uno dopo l'altro; al secondo che funziona basta
    fatti = []
    for v in voci:
        fatti.append(prova(server, v))
        if len([x for x in fatti if x['ok']]) >= 2:
            break
        time.sleep(0.5)
    return fatti


def chiudi_server_locali():
    # i server locali aperti dai link (mega, hls...) si fermano quando parte un video: qui non parte, e Kodi non si chiude
    import gc, socketserver
    for x in gc.get_objects():
        try:
            if isinstance(x, socketserver.BaseServer):
                if hasattr(x, 'running'):
                    x.running = False
                else:
                    threading.Thread(target=x.shutdown, daemon=True).start()
        except Exception:
            pass
    fine = time.time() + 8
    while time.time() < fine and len([t for t in threading.enumerate() if t is not threading.current_thread()]) > 0:
        time.sleep(0.2)


try:
    link = json.load(open(os.path.join(USCITA, 'link.json'), encoding='utf8'))
    with futures.ThreadPoolExecutor(8) as ex:
        lavori = [ex.submit(un_server, s, v) for s, v in sorted(link.items())]
        tutti = [x for l in lavori for x in l.result()]
    with open(os.path.join(USCITA, '_server.tmp'), 'w', encoding='utf8') as f:
        json.dump(tutti, f, ensure_ascii=False, indent=1)
    chiudi_server_locali()
    os.replace(os.path.join(USCITA, '_server.tmp'), os.path.join(USCITA, '_server.json'))
finally:
    from core import script_ended
    script_ended()
