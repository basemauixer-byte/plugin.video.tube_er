# TUBE.ER 11.00.22 — INVIDIOUS / ZMRD|HAUS

Addon pro Kodi 22 Piers s jedním aktivním serverem. Přepíná se v první
kategorii nastavení nebo tlačítkem v hlavní nabídce. Výchozí je INVIDIOUS;
uložené nastavení Invidious zůstává zachované.

## Nastavení
1. V `INSTANCE → AKTIVNÍ SERVER` zvolte INVIDIOUS nebo ZMRD|HAUS.
2. INVIDIOUS používá dosavadní URL, účet/SID a nastavení oblíbeného playlistu.
3. ZMRD|HAUS má samostatnou kategorii: URL, uživatel a heslo. Výchozí adresa
   je `https://yt.south-fork.uk`. Účet patří dané instanci ZMRD|HAUS.
4. Přihlášení proběhne při prvním požadavku; lze ho ověřit přes
   `SPRÁVA AKTIVNÍHO SERVERU → OVĚŘIT / OBNOVIT PŘIHLÁŠENÍ`.

Adresy této instalace:
- INVIDIOUS: `http://192.168.200.100:53000` / `https://tube.south-fork.uk`
- ZMRD|HAUS: `http://192.168.200.100:58080` / `https://yt.south-fork.uk`

ZMRD|HAUS v této instalaci vydává Secure cookie, proto pro účet použijte HTTPS.
HTTP adresa sama nestačí; addon bezpečnost cookie nesnižuje. Hesla nejsou
součástí balíčku. Neaktivní server se při přepnutí nepoužívá a TV přijímač
ZMRD|HAUS je při aktivním INVIDIOUS vypnutý.

## Knihovna a playlisty
Vyhledávání, kanály, trendy a přehrávání používají zvolený backend. ZMRD|HAUS
knihovna používá nativní `/api/p/yt/*`: vytvoření, přejmenování, smazání playlistu,
přidávání/odebírání videí a přesun na zadanou pozici (číslování od 1).
<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:256470dc9e438a7677df792f87b07b619c4914d975c48c8661bba7b3570cf604 -->

Z kontextového menu lze přidat video do playlistu, oblíbených, Přehrát později
nebo Nelíbí se; ve vlastním seznamu jej lze odebrat.
Odebrání videa je dostupné ve vlastních serverových playlistech (`HP…`)
a seznamech Likes / Dislikes / Watch later. Veřejné playlisty a mixy YouTube
lze přehrávat a odeslat na jiné zařízení; jejich obsah tímto API upravovat nelze.
Celý playlist lze smazat pouze u vlastního `HP…`, nikoli u vestavěných seznamů.
Doplněk kontroluje cíl a tvar příkazu také před odesláním, takže neúplný příkaz
pro odebrání videa nespustí smazání celého playlistu.

<!-- /coderabbit-ai-generated:v1 -->

Správa serveru nabízí seznamy Likes / Dislikes / Watch later, přihlášení,
import s náhledem a export zálohy. Kontextové akce kanálu spravují skutečné
odběry ZMRD|HAUS. Historie je serverová; pozice běžícího videa tohoto addonu se
při povolené synchronizaci odesílá každých 15 sekund. Přehrávání po změně účtu
se nezapisuje do historie nového účtu. Posledních až 15 sekund před ukončením
může v uložené pozici chybět; automatický návrat na uloženou pozici není přidán.

Cache, historie a offline knihovna jsou oddělené podle serveru a účtu.
Původní offline soubory zůstávají zachované a první profil Invidious je
převezme kopií. Soukromé playlisty se neposílají do YouTube jako fallback.
Přehrání nativního seznamu používá celý seznam, s limitem 10 000 videí.

## Kodi jako TV a odesílání na jiné zařízení
V kategorii ZMRD|HAUS zapněte přijímač a nastavte název, výchozí
`XBMC : HOSTNAME`. HOSTNAME se nahradí názvem počítače. Zařízení musí být
přihlášena ke stejnému účtu ZMRD|HAUS. Kodi se registruje jako TV (`tv=1`).
Vypnutí přijímače ponechá přehrávání běžet a zařízení zmizí ze seznamu serveru
nejpozději do 75 sekund.

Podporovaný upstream protokol: spuštění videa s časem a kontextem playlistu,
play/pause, relativní seek (až ±3600 s), stop (podle ZMRD|HAUS znamená pauzu).
Při playlistu Kodi pokračuje dalšími videi. Ovládání se týká pouze obsahu
přijatého tímto přijímačem. Kodi může rovněž odesílat video/playlist na jiné
zařízení a nabídne přepínání přehrávání, ±10/60 s a vlastní relativní posun.
Hlasitost a samostatné next/previous příkazy upstream cast API nemá.

## RÁDIO / HUDBA : ZMRD|HAUS
Nová nabídka zpřístupňuje stejné serverové hudební API jako web:
- hudební návrhy / topic shelves z YouTube,
- hledání skladeb, interpretů a alb,
- alba a stránky interpretů,
- rádio podle skladby či interpreta a přehrání vráceného mixu.

Rychlé návrhy vycházejí z posledního videa v serverové historii. Osobní
hudební `recent` a `likes` webového přehrávače žijí v úložišti konkrétního
prohlížeče a serverové API je nevystavuje. Kodi je proto nepřebírá. Rádio
zařadí aktuální várku skladeb do Kodi fronty (živě ověřen mix 25 skladeb),
bez nekonečného automatického prodlužování. Používá současnou cestu
přehrávání addonu včetně nastavení kvality; není to samostatný audio-only engine.

## Ověření a stav
Lokální kontraktové/regresní testy a stejná sada v Pythonu Kodi Flatpaku.
Testy nahrazují Kodi GUI/IAPC rozhraní; nenahrazují ruční zkoušku obrazovek a
přehrávání po instalaci. Živě ověřeno přihlášení, knihovna obou serverů,
ZMRD|HAUS historie/export, chráněné obrázky, hudební API, syntetický TV přijímač
se všemi čtyřmi příkazy a celý životní cyklus dočasného playlistu včetně úklidu.

Nasazení a jeho ověření jsou zaznamenané v projektovém HANDOFF.md. Rozsah
dalších API je popsán v souboru `API-COVERAGE.md`.
