# -*- coding: utf-8 -*-
# Mette nel Kodi portable (cartella KODI) l'italiano e InputStream Adaptive, dal sito ufficiale di Kodi.
# InputStream serve perche S4Me lo cerca gia quando prepara i link YouTube: se manca prova a installarlo.
import io, os, re, urllib.request, zipfile

SITO = 'https://mirrors.kodi.tv/addons/omega/'
ADDONS = os.path.join(os.environ.get('KODI') or r'C:\kodi', 'portable_data', 'addons')


def scarica(url):
    for giro in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read()
        except OSError:
            if giro == 2:
                raise


def installa(cartella, nome):
    elenco = scarica(SITO + cartella + '/').decode('utf8', 'replace')
    versioni = set(re.findall(re.escape(nome) + r'-([\d.]+)\.zip', elenco))
    ultima = max(versioni, key=lambda v: [int(x) for x in v.split('.')])
    zipfile.ZipFile(io.BytesIO(scarica('%s%s/%s-%s.zip' % (SITO, cartella, nome, ultima)))).extractall(ADDONS)
    print(nome, ultima)


def impostazioni():
    # niente aggiornamenti automatici degli addon durante la prova
    cartella = os.path.join(os.path.dirname(ADDONS), 'userdata')
    os.makedirs(cartella, exist_ok=True)
    with open(os.path.join(cartella, 'guisettings.xml'), 'w', encoding='utf8') as f:
        f.write('<settings version="2">\n    <setting id="general.addonupdates">2</setting>\n</settings>\n')


if __name__ == '__main__':
    os.makedirs(ADDONS, exist_ok=True)
    impostazioni()
    installa('resource.language.it_it', 'resource.language.it_it')
    installa('inputstream.adaptive+windows-x86_64', 'inputstream.adaptive')
