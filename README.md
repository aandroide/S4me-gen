# S4me-gen

Controllo automatico dei canali di S4Me (Stream4me) dentro un Kodi vero, su GitHub. Non serve il PC acceso.

## Come funziona

L'Action **Controlla canali con Kodi** parte ogni giorno e anche a mano:

1. scarica Kodi dal sito ufficiale e lo avvia portable su Windows, in italiano e con InputStream Adaptive;
2. ci mette S4Me, preso dal ramo test;
3. prova di ogni canale attivo i menu, la pagina successiva, la ricerca, TMDB e i link, e di ogni server l'inizio del video;
4. scrive il rapporto in `rapporti/kodi/ultimo.md`, con gli errori nuovi e quelli risolti rispetto alla volta prima.

Per avviarla a mano: Actions, "Controlla canali con Kodi", Run workflow. Si possono scegliere i canali (vuoto per tutti) e il ramo di S4Me.

## Limiti

- Le macchine di GitHub non sono in Italia: i siti che bloccano fuori Italia possono dare errore anche se da casa funzionano.
- I siti protetti da Cloudflare vengono solo segnalati, la verifica non viene superata.
- I video non vengono riprodotti: si scarica solo l'inizio. Quelli protetti da DRM non si provano.

## File

| Cartella | Cosa contiene |
|---|---|
| `strumenti/kodi_vero/` | Gli script: `prepara_kodi.py` (italiano e InputStream), `controllo_canali.py` (avvia Kodi e scrive il rapporto), gli altri girano dentro Kodi. |
| `rapporti/kodi/` | L'ultimo rapporto e gli errori della volta prima, per il confronto. |
