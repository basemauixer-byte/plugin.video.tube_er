# Pokrytí API a ověření

Výchozí zdroj kontraktů: [ZMRD|HAUS server](https://github.com/biolend83/tubehaus/blob/cd98da62130d6e1e5dc229ef4d00c3c544856deb/server/tubehaus_server.py),
[cast klient](https://github.com/biolend83/tubehaus/blob/cd98da62130d6e1e5dc229ef4d00c3c544856deb/web/y/cast.js),
[hudební klient](https://github.com/biolend83/tubehaus/blob/cd98da62130d6e1e5dc229ef4d00c3c544856deb/web/y/music.js).
HEAD ověřen 2026-11-17. Nasazená instance při prvním ověření ještě využívala
Invidious pro veřejná data; novější upstream má vlastní engine. Adaptace
knihovny závisí na nativním API, veřejná data na zachovaném Invidious formátu.

| Oblast / endpointy | Implementace Kodi |
|---|---|
| POST `/api/p/auth/login` | Samostatná session, cookie jar, obnovení read-only požadavku po expiraci; zápisy se neopakují automaticky. |
| `/api/v1/search`, popular/trending, channels/tabs, videos, playlists | Dosavadní procházení/přehrávání přes aktivní server. Veřejná API mohou také vyžadovat ZMRD|HAUS přihlášení. |
| GET `/api/p/yt/lib`, `/pl` | Knihovna, vlastní playlisty, Likes, Dislikes, Watch later, stránkování. |
| POST `/pl/new`, `/pl/rename`, `/pl/del`, `/pl/move`, `/list` | Vytvoření/přejmenování/smazání, přesun, přidání/odebrání; zapojeno do Kodi UI. |
| POST `/sub`, GET `/feed` | Skutečné serverové odběry a feed, nikoli místní kopie odběrů. |
| GET `/hist`, POST `/hist/del` | Historie a odebrání konkrétního videa z kontextového menu. |
| POST `/pos` | Pravidelné ukládání pozice a metadat pouze u přehrávání ze stejného profilu. |
| GET `/pos` | Dostupný v HTTP klientu; automatické resume v UI nebylo přidáno. |
| GET `/export`, POST `/import` | Kompletní ZMRD|HAUS JSON záloha; import s dry-run náhledem a potvrzením uživatele. |
| GET `/cast/devices`, `/cast/wait`, POST `/cast/send` | TV přijímač a odesílač; play(t,list), toggle, seek, stop. Živé ověření izolovaným syntetickým přijímačem. |
| GET `/music/search`, `/music/album`, `/music/artist`, `/music/mix`, `/topic?key=music` | Nativní hudební vyhledávání, alba/interpreti, rádio a návrhy; zapojeno do UI. |
| GET `/music/lyrics`, `/music/song` | Dostupné přes native service/HTTP klient; vlastní obrazovka textů ani automatická náhrada nahrávky nejsou přidány. |
| Chráněné `/vi`, `/ggpht`, captions, HLS/media URL stejné instance | Lokální loopback proxy; cookie zůstává v session. HLS relativní odkazy a Range se zachovávají. |
| POST `/subs/import` | Samostatná obrazovka není přidána; odběry lze hromadně importovat obecnou importní funkcí serveru. |
| Party / watch-together, chat / reakce | Neimplementováno do Kodi UI. |
| Server downloads `/dl`, heatmaps, DeArrow, personalizace Shorts | Samostatné ovládání v Kodi není přidáno; dosavadní funkce addonu zůstávají. |
| Registrace / změna hesla / OIDC / administrace | Provádí se ve webu serveru; addon používá běžný účet. |

Všechna API nejsou slepě vystavena jako obecný správce serveru. Výše je přesně
rozlišena funkčnost dostupná z Kodi UI a HTTP operace použitelné pro další rozšíření.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:d0b3e636d50516e7e8acfe68351067d13cb7fa6b11daf2ce1a0ab9e3b08cebad -->

## Aktualizace 2026-11-19: cache, widgety a texty skladeb

Hudební seznamy nově nabízejí samostatný dialog textu skladby přes `/api/p/yt/music/lyrics`, spuštěný z kontextového menu. Starší řádek tabulky výše zachycuje předchozí rozsah UI. Odpovědi vybraných nativních metadat se sdílejí v nastavitelné cache podle serveru/účtu; místní knihovna čte pouze požadovanou SQL stránku pro widget. Popis nastavení a přenositelného modulu pohledů je v [README---PERFORMANCE.md](README---PERFORMANCE.md). Živá dostupnost nasazených endpointů ani přehrávání nebyly v tomto sandboxu potvrzeny.

## Živé testy

<!-- /coderabbit-ai-generated:v1 -->
- `tools/live_check.py`: read-only knihovna obou serverů, ZMRD|HAUS historie,
  metadata/streamy, export, přístup k chráněnému náhledu přes lokální proxy.
- `tools/cast_protocol_check.py`: nový dočasný syntetický TV receiver;
  odeslání a vyčtení příkazů bez spuštění obsahu na skutečném zařízení.
- `tools/playlist_lifecycle_check.py`: pouze nově vytvořený unikátní testovací
  playlist, vytvoření/prázdný obsah/přidání/přesun/přejmenování/odebrání/smazání;
  kontrola úklidu. Původní uživatelské playlisty se neupravují.

Souhrny bez citlivých dat: `live-check-results.json`, `cast-live-results.json`,
`playlist-live-results.json`. Přístupy nejsou součástí balíčku ani výsledkových JSON. Soukromé
PROJECT---CREDENTIALS.md a upstream/ jsou ignorované; snapshot může obsahovat
původní přihlašovací údaje.

## Omezení ověření
Automatické testy běžely lokálně i v Pythonu 3.14.9 uvnitř Kodi Flatpaku se
skutečnými instalovanými requests/urllib3 knihovnami. Kodi GUI a IAPC jsou v
automatických testech nahrazeny. Skutečné rozhraní a přehrávání na TV vyžadují také ruční zkoušku
v běžícím Kodi po nasazení.

Kodi API/settings ověřováno proti oficiální dokumentaci:
[Settings API](https://xbmc.github.io/docs.kodi.tv/master/kodi-dev-kit/group__python__xbmcaddon.html),
[moderní XML nastavení](https://kodi.wiki/view/Add-on_settings_conversion).
Nová nastavení používají moderní formát včetně `<hidden>true</hidden>` pro hesla.
