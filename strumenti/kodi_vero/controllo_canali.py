# -*- coding: utf-8 -*-
# Controllo di tutti i canali attivi di S4Me dentro un Kodi vero: prova i canali a gruppi e scrive un rapporto.
#   python controllo_canali.py                 tutti i canali
#   python controllo_canali.py nyaa hd4me      solo questi
# Lo usa l'Action "Controlla canali con Kodi". Usa un Kodi portable per Windows, nella cartella KODI.
# Rapporto: rapporti/kodi/ultimo.md, con le differenze dalla volta prima (precedente.json).
# I link trovati restano nella cartella temporanea: nella repo pubblica non vanno.
# Uscita: 0 nessun errore nuovo, 1 errori nuovi, 2 controllo non fatto (Kodi gia aperto o bloccato).
import glob, json, os, re, socket, struct, subprocess, sys, tempfile, time

QUI = os.path.dirname(os.path.abspath(__file__))
# Kodi portable: programma, dati e addon stanno tutti in KODI, separati da un eventuale Kodi installato
KODI = os.environ.get('KODI') or r'C:\kodi'
CASA = os.path.join(KODI, 'portable_data')
ADDON = os.path.join(CASA, 'addons', 'plugin.video.s4me')
LOG = os.path.join(CASA, 'kodi.log')
AVVIO = [os.path.join(KODI, 'kodi.exe'), '-p']
RAPPORTI = os.environ.get('RAPPORTI') or os.path.join(os.path.dirname(os.path.dirname(QUI)), 'rapporti', 'kodi')
LAVORO = os.environ.get('LAVORO') or os.path.join(tempfile.gettempdir(), 'controllo_canali')
GRUPPI = 6
LENTI = ['bitsearch', 'raiplay', 'justwatch', 'animeunity', 'cineblog01', '1337x', 'mediasetplay', 'streamingcommunity', 'la7']
processo = None


def rpc(metodo, parametri=None, timeout=30):
    # JSON-RPC di Kodi, solo da questo computer. Sullo stesso canale arrivano anche le notifiche, senza id
    richiesta = {'jsonrpc': '2.0', 'id': 1, 'method': metodo}
    if parametri is not None:
        richiesta['params'] = parametri
    fine, testo, lettore = time.time() + timeout, b'', json.JSONDecoder()
    with socket.create_connection(('127.0.0.1', 9090), timeout) as s:
        s.sendall(json.dumps(richiesta).encode('utf8'))
        while time.time() < fine:
            s.settimeout(max(.1, fine - time.time()))
            pezzo = s.recv(65536)
            if not pezzo:
                break
            testo += pezzo
            try:
                resto = testo.decode('utf8').lstrip()
                while resto:
                    dati, n = lettore.raw_decode(resto)
                    if dati.get('id') == 1:
                        if 'error' in dati:
                            raise RuntimeError('%s: %s' % (metodo, dati['error']))
                        return dati.get('result')
                    resto = resto[n:].lstrip()
            except ValueError:
                continue
    raise OSError('Kodi non risponde a ' + metodo)


def aperto():
    return bool(processo) and processo.poll() is None


def altro_kodi():
    return 'kodi.exe' in subprocess.run(['tasklist', '/fi', 'imagename eq kodi.exe'], capture_output=True, text=True).stdout.lower()


def avvia():
    global processo
    processo = subprocess.Popen(AVVIO, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def chiudi():
    try:
        rpc('Application.Quit', timeout=10)
    except Exception:
        pass
    try:
        processo.wait(40)
    except subprocess.TimeoutExpired:
        processo.terminate()


def calmo():
    # al primo avvio Kodi installa i suoi componenti: finche scrive nel log non gli si cambia niente
    fine, prima = time.time() + 60, -1
    while time.time() < fine and os.path.getsize(LOG) != prima:
        prima = os.path.getsize(LOG)
        time.sleep(6)


def attiva_addon():
    # gli addon copiati a mano partono disattivati. L'italiano prima di S4Me, che legge la lingua all'avvio
    calmo()
    for addon in ('inputstream.adaptive', 'resource.language.it_it', 'plugin.video.s4me'):
        if not os.path.isdir(os.path.join(CASA, 'addons', addon)):
            print('manca ' + addon)
            continue
        if not rpc('Addons.GetAddonDetails', {'addonid': addon, 'properties': ['enabled']})['addon']['enabled']:
            rpc('Addons.SetAddonEnabled', {'addonid': addon, 'enabled': True})
            time.sleep(15 if 's4me' in addon else 1)          # primo avvio del servizio di S4Me
        if 'language' in addon and rpc('Settings.GetSettingValue', {'setting': 'locale.language'})['value'] != addon:
            rpc('Settings.SetSettingValue', {'setting': 'locale.language', 'value': addon})
            time.sleep(3)
    print('Lingua di Kodi: ' + rpc('Settings.GetSettingValue', {'setting': 'locale.language'})['value'])


def pronto(secondi):
    fine = time.time() + secondi
    while time.time() < fine:
        try:
            if rpc('JSONRPC.Ping', timeout=4) == 'pong':
                return True
        except Exception:
            time.sleep(1)
    return False


def lancia(comando):
    # EventServer di Kodi, solo da questo computer
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    uid = int(time.time() * 1000) % 2 ** 31

    def manda(tipo, p):
        s.sendto(b'XBMC\x02\x00' + struct.pack('!HIIHI', tipo, 1, 1, len(p), uid) + b'\0' * 10 + p, ('127.0.0.1', 9777))
    manda(1, b'controllo\0' + b'\0' + struct.pack('!HII', 0, 0, 0))
    time.sleep(.3)
    manda(10, b'\x01' + comando.encode('utf8') + b'\0')
    time.sleep(.5)
    manda(2, b'')


def attivi():
    r = []
    for f in sorted(glob.glob(os.path.join(ADDON, 'channels', '*.json'))):
        if json.load(open(f, encoding='utf8')).get('active'):
            r.append(os.path.basename(f)[:-5])
    return r


def chiave(canale, v):
    return canale + '|' + re.sub(r'\d+|"[^"]*"|:.*', '', v['dove'] + v['cosa'])


def server(cartella, ris):
    # i link raccolti oggi, piu' gli ultimi che funzionavano per i server che oggi non sono capitati
    memoria = os.path.join(LAVORO, 'link_buoni.json')
    buoni = json.load(open(memoria, encoding='utf8')) if os.path.exists(memoria) else {}
    link = {}
    for c in ris.values():
        for v in c.get('link', []):
            if len(link.setdefault(v['server'], [])) < 4:
                link[v['server']].append(v)
    for s, v in buoni.items():
        link.setdefault(s, []).append(v) if s not in link else None
    if not link:
        return []
    json.dump(link, open(os.path.join(cartella, 'link.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    lancia('RunScript(%s,%s)' % (os.path.join(QUI, 'dentro_server.py').replace('\\', '/'), cartella.replace('\\', '/')))
    esito, fine = os.path.join(cartella, '_server.json'), time.time() + 240
    while not os.path.exists(esito) and time.time() < fine and aperto():
        time.sleep(1)
    if not os.path.exists(esito):
        return [{'server': 'controllo server', 'ok': False, 'canale': '-', 'titolo': '-', 'perche': 'non ha finito in 4 minuti', 'log': []}]
    serv = json.load(open(esito, encoding='utf8'))
    for v in serv:
        if v['ok'] and not re.search(r'[~?&=]exp(?:ires)?=\d', v['url']):    # quelli che scadono non servono domani
            buoni[v['server']] = {x: v[x] for x in ('server', 'url', 'titolo', 'canale')}
    json.dump(buoni, open(memoria, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    return serv


def prova_canali(cartella, canali):
    os.makedirs(cartella, exist_ok=True)
    ordinati = [c for c in LENTI if c in canali] + [c for c in canali if c not in LENTI]
    gruppi = [ordinati[i::GRUPPI] for i in range(GRUPPI)]
    for g in gruppi:
        if g:
            lancia('RunScript(%s,%s,"%s")' % (os.path.join(QUI, 'dentro_kodi.py').replace('\\', '/'), cartella.replace('\\', '/'), ','.join(g)))
            time.sleep(1)
    fine = time.time() + 60 + 200 * max(len(g) for g in gruppi)
    while time.time() < fine:
        fatti = [c for c in canali if os.path.exists(os.path.join(cartella, c + '.json'))]
        if len(fatti) == len(canali) or not aperto():
            break
        time.sleep(2)
    ris = {c: json.load(open(os.path.join(cartella, c + '.json'), encoding='utf8')) for c in fatti}
    for c in canali:
        ris.setdefault(c, {'canale': c, 'errori': [{'dove': 'controllo', 'cosa': 'nessuna risposta dal canale'}], 'avvisi': [], 'menu': [], 'dettagli': []})
    return ris


def main():
    voluti = [x for x in sys.argv[1:] if not x.startswith('-')]
    canali = voluti or attivi()
    if altro_kodi():
        print('Un altro Kodi e aperto: controllo non fatto')
        return 2
    avvia()
    time.sleep(4)
    if not pronto(90):
        print('Kodi non risponde: controllo non fatto')
        chiudi()
        return 2
    attiva_addon()
    inizio, byte = time.time(), os.path.getsize(LOG)
    cartella = os.path.join(LAVORO, time.strftime('%Y-%m-%d_%H%M%S'))
    os.makedirs(RAPPORTI, exist_ok=True)
    ris = prova_canali(cartella, canali)
    memoria = os.path.join(RAPPORTI, 'precedente.json')
    prima = json.load(open(memoria, encoding='utf8')) if os.path.exists(memoria) else None
    # un errore nuovo si riprova subito una volta: spesso e' il sito che non ha risposto
    passeggeri = []
    sospetti = [c for c, r in ris.items() if prima is not None and any(chiave(c, v) not in prima for v in r['errori'])]
    if sospetti and aperto():
        time.sleep(5)
        for c, r in prova_canali(os.path.join(cartella, 'seconda'), sospetti).items():
            dopo = set(chiave(c, v) for v in r['errori'])
            passeggeri += ['%s - %s: %s' % (c, v['dove'], v['cosa']) for v in ris[c]['errori'] if chiave(c, v) not in dopo and chiave(c, v) not in prima]
            if len(r['errori']) <= len(ris[c]['errori']):
                ris[c] = r
    serv = server(cartella, ris) if '--senza-server' not in sys.argv else []
    with open(LOG, 'rb') as f:
        if os.path.getsize(LOG) >= byte:
            f.seek(byte)
        log = f.read().decode('utf8', 'replace')
    trace = [re.sub(r'\s+', ' ', t)[:400] for t in re.findall(r'Traceback \(most recent call last\)[\s\S]{0,1500}?\n(?=\d{4}-)', log) if 'plugin.video.s4me' in t or 'dentro_kodi' in t]
    chiudi()

    ora = {chiave(c, v): '%s - %s: %s' % (c, v['dove'], v['cosa']) for c, r in ris.items() for v in r['errori']}
    for s in sorted(set(x['server'] for x in serv)):
        prove = [x for x in serv if x['server'] == s]
        if not any(x['ok'] or x['ok'] is None for x in prove):
            ora['server ' + s] = 'server %s: 0 link buoni su %d (%s)' % (s, len(prove), prove[0]['perche'][:160])
    nuovi = [t for h, t in ora.items() if prima is not None and h not in prima]
    risolti = [t for h, t in (prima or {}).items() if h not in ora and (h.split('|')[0] in ris or h.startswith('server '))]
    if not voluti:
        json.dump(ora, open(memoria, 'w', encoding='utf8'), ensure_ascii=False, indent=1)

    r = ['# Controllo canali S4Me, %s' % time.strftime('%d/%m/%Y %H:%M'), '']
    r.append('%d canali in %d secondi, %d con errori, %d protetti.' % (len(ris), time.time() - inizio, len([1 for x in ris.values() if x['errori']]), len([1 for x in ris.values() if x.get('protetto')])))
    bloccati = [c for c in canali if ris[c].get('protetto')]
    if bloccati:
        r += ['', 'Bloccati da Cloudflare sulla macchina di prova, da controllare in casa: %s.' % ', '.join(bloccati)]
    if prima is not None:
        r += ['', '## Errori nuovi'] + (['- ' + x for x in nuovi] or ['Nessuno.']) + ['', '## Passeggeri, spariti alla seconda prova'] + (['- ' + x for x in passeggeri] or ['Nessuno.']) + ['', '## Risolti'] + (['- ' + x for x in risolti] or ['Nessuno.'])
    r += ['', '| Canale | Elenchi | Voci | Con TMDB | Link | Ricerca | Errori | Avvisi | Secondi |', '|---|---|---|---|---|---|---|---|---|']
    for c in canali:
        x = ris[c]
        cont, tm = sum(m.get('contenuti', 0) for m in x['menu']), sum(m.get('tmdb', 0) for m in x['menu'])
        r.append('| %s%s | %d | %d | %s | %s | %s | %d | %d | %s |' % (
            c, ' (protetto)' if x.get('protetto') else '', len(x['menu']), sum(m['voci'] for m in x['menu']), '%d/%d' % (tm, cont) if cont else '-',
            max([d.get('link', 0) for d in x['dettagli']] or [0]) if x['dettagli'] else '-', x.get('ricerca', {}).get('voci', '-'),
            len(x['errori']), len(x['avvisi']), x.get('secondi', '-')))
    if serv:
        r += ['', '## Server', '', '| Server | Buoni | Dove | Esito |', '|---|---|---|---|']
        for s in sorted(set(x['server'] for x in serv)):
            prove = [x for x in serv if x['server'] == s]
            male = [x for x in prove if not x['ok']]
            r.append('| %s | %d/%d | %s | %s |' % (s, len([1 for x in prove if x['ok']]), len(prove), ', '.join(sorted(set(x['canale'] for x in prove))),
                                                  'funziona' if not male else '; '.join(dict.fromkeys(x['perche'][:170].replace('|', '/') for x in male))))
    for titolo, tipo in (('Errori', 'errori'), ('Avvisi da guardare', 'avvisi')):
        r += ['', '## ' + titolo]
        for c in canali:
            r += ['- **%s**, %s: %s' % (c, v['dove'], v['cosa']) for v in ris[c][tipo]]
    r += ['', '## Titoli non riconosciuti da TMDB']
    for c in canali:
        t = ris[c].get('senza_tmdb', [])
        if t:
            r.append('- **%s** (%d): %s' % (c, len(t), '; '.join('%s%s' % (x[1], ' (%s)' % x[2] if x[2] else '') for x in t[:12])))
    r += ['', '## Errori nel log di Kodi'] + (['- ' + x for x in dict.fromkeys(trace)] or ['Nessuno.'])
    testo = '\n'.join(r) + '\n'
    for p in (os.path.join(cartella, 'rapporto.md'), os.path.join(RAPPORTI, 'ultimo.md')):
        open(p, 'w', encoding='utf8').write(testo)
    sys.stdout.reconfigure(encoding='utf8')
    print(testo)
    return 1 if (nuovi if prima is not None else ora) else 0


if __name__ == '__main__':
    sys.exit(main())
