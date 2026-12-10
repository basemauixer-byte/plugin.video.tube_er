1. Jaké další addony tube_er využívá a jak musí být nastaveny?
Aby fungovalo přehrávání a generování automatických titulků, tube_er se spoléhá na tyto doplňky:
script.module.yt-dlp a service.yt-dlp: Srdce extrakce. Kód se nejprve snaží spojit se service.yt-dlp (přes iapc). Pokud to selže, padá na lokální import yt_dlp.
script.module.js_runtimes: Toto je kritické pro tvůj úklid systému. Z logů a kódu je vidět, že dřív si tube_er tahal Deno sám. Nyní kód volá _get_js_runtimes(), což znamená, že můžeš smazat všechny ostatní doplňky, které stahovaly Deno, a ponechat v Kodi POUZE script.module.js_runtimes. Ten poskytne deno pro yt-dlp, aby dokázal rozluštit JS challenge od YouTube (bez toho se titulky ani video nestáhnou – v logu jsi měl chybu No supported JavaScript runtime could be found).
inputstream.adaptive: Nutné pro DASH streamy (vysoká kvalita videa nad 720p).
script.module.nuttig a script.module.iapc: Knihovny pro komunikaci a tvorbu menu.
2. Jaké další soubory, balíčky a skripty využívá a kde jsou umístěny?
Systémový balíček yt-dlp (CLI): Tvůj kód v ytdlp.py obsahuje volání přes modul subprocess. Aby to fungovalo, tvůj operační systém (Linux) MUSÍ mít nainstalovaný balíček yt-dlp (např. přes apt, pacman nebo pip).
Fyzické titulky: Skript je stahuje a čistí do složky: special://profile/addon_data/plugin.video.tube_er/subtitles/.
Binárky Deno/QuickJS: Spravuje je výhradně script.module.js_runtimes ve složce special://profile/addon_data/script.module.js_runtimes/bin/.
3. Konfigurační soubory a co musí obsahovat
cookies.txt: Zásadní soubor. Je uložen v special://profile/addon_data/plugin.video.tube_er/cookies.txt. MUSÍ být v tzv. Netscape formátu (tabulátory oddělené hodnoty, nikoliv JSON!). Bez něj YT hází chyby HTTP 429 (Too Many Requests) nebo 403 (Forbidden) u titulků.
settings.xml (Tube_er): Zde se zapíná subtitles.auto_translate (bool) a subtitles.target_lang (např. cs). Také se zde povolují JS runtimes (js.enabled = true).
Databáze: special://profile/DATA--TUBE/TUBE--DATABASE.sqlite (Cachuje výsledky z API, aby se urychlilo načítání Kodi).
4. Co je potřeba vykonat, aby vše fungovalo ve Flatpak?
Tohle je ten největší kámen úrazu. Flatpak je izolovaný sandbox (vězení). Tvůj kód chytře detekuje /.flatpak-info a pokud ho najde, použije příkaz:
flatpak-spawn --host yt-dlp ...
Aby toto fungovalo, musí být splněny dvě podmínky mimo Kodi:
Na hostitelském systému (tvém skutečném Linuxu) musí být funkční yt-dlp (yt-dlp --version musí projít).
Kodi ve Flatpaku musí mít právo mluvit s hostitelským systémem. Musíš mu přidělit oprávnění k D-Bus session, jinak flatpak-spawn selže a titulky se nestáhnou.
Zde je slíbený, profesionálně strukturovaný návrh dokumentace, který si můžeš uložit k projektu, aby bylo nasazení na jakýkoliv nový stroj otázkou pár minut.
Návrh souboru README.md pro plugin.video.tube_er
code
Markdown
# TUBE.ER - YouTube Client for Kodi

Tube_er je pokročilý doplněk pro Kodi, který umožňuje sledování YouTube videí, správu odběrů, historii a stahování automaticky překládaných titulků bez nutnosti API klíče, s využitím Invidious API a `yt-dlp`.

Tento dokument popisuje architekturu, nutné závislosti a specifika pro bezproblémový běh, zejména v prostředí **Flatpak**.

---

## 1. Architektura a Závislosti (Kodi Addons)

Aby doplněk fungoval (včetně vysokých rozlišení a stahování titulků), vyžaduje v Kodi instalaci následujících doplňků:

*   **`script.module.nuttig`** & **`script.module.iapc`** (Jádro a komunikace)
*   **`script.module.yt-dlp`** & **`service.yt-dlp`** (Extrakce streamů)
*   **`inputstream.adaptive`** (Přehrávání DASH/HLS streamů pro 1080p a 4K)
*   **`script.module.js_runtimes`** (Nezbytné pro obcházení bot-protekce YouTube)

> ⚠️ **DŮLEŽITÉ K JS RUNTIMES:** 
> V minulosti doplňky stahovaly vlastní binárky Deno. **Toto bylo sjednoceno.** Odinstalujte z Kodi všechny staré manažery (např. v rámci `service.yt-dlp`) a ponechte **pouze** `script.module.js_runtimes`. Tube_er si s ním automaticky povídá a získává z něj cestu k modulu Deno/QuickJS.

---

## 2. Podpora Titulků a Anti-Roll-Up filtr

YouTube již neposkytuje čisté české titulky přes otevřené API bez přihlášení. Tube_er to řeší kombinací systémového `yt-dlp` a vlastního Python parseru:

1. Modul zavolá systémový (host) `yt-dlp`, aby extrahoval původní anglické titulky s požadavkem na automatický překlad do češtiny (`&tlang=cs`).
2. Titulky jsou staženy do formátu VTT.
3. **Interní čistící modul (Anti-Roll-Up)** následně přečte stažený VTT soubor, odstraní z něj pozicování (`align:start`), skryté YT tagy (`<c>`) a duplikované překrývající se řádky.
4. Výsledkem je čistý soubor uložený v:
   `special://profile/addon_data/plugin.video.tube_er/subtitles/`
5. Kodi tento soubor načte s prioritou a krásně jej vycentruje na střed obrazovky.

---

## 3. Konfigurace (Cookies)

Pro obcházení věkového omezení a stahování titulků (HTTP 429/403 chyby) je absolutně **kritické** poskytnout doplňku soubor s Cookies.

*   **Umístění:** `~/.kodi/userdata/addon_data/plugin.video.tube_er/cookies.txt` (nebo ekvivalentní cesta ve Flatpaku).
*   **Formát:** Soubor MUSÍ být exportován ve formátu **Netscape HTTP Cookie File**. (Lze využít rozšíření pro prohlížeč jako *Get cookies.txt LOCALLY*).
*   Soubor **nesmí** být ve formátu JSON!

---

## 4. Instalace a běh ve FLATPAK (Linux)

Doplněk má speciální rutinu pro Flatpak. Protože běží v izolovaném sandboxu a potřebuje provádět extrakci titulků přes výkonný CLI nástroj, využívá příkaz `flatpak-spawn --host yt-dlp`. 

Aby to fungovalo na novém stroji, postupujte následovně:

### Krok 1: Instalace yt-dlp na Hostitelský OS
Flatpak kontejner nedokáže updatovat yt-dlp dostatečně rychle. Nainstalujte jej přímo do vašeho Linuxu:
```bash
# Pro Arch Linux:
sudo pacman -S yt-dlp

# Pro Ubuntu/Debian:
sudo apt install yt-dlp
Krok 2: Přidělení práv pro Flatpak Kodi
Kodi ve Flatpaku musí mít právo "prokopnout" se ven z kontejneru a zavolat hostitelský příkaz. Toto povolíte příkazem v terminálu:
code
Bash
flatpak override --user --talk-name=org.freedesktop.Flatpak tv.kodi.Kodi
(Pokud používáte globální instalaci Flatpaku, vynechte parametr --user).
Krok 3: Ověření
Spusťte Kodi, přehrajte video s povoleným automatickým překladem.
V logu (~/.var/app/tv.kodi.Kodi/data/temp/kodi.log) byste měli vidět:
INFO :: Downloading subtitles via CLI: /usr/bin/flatpak-spawn --host /usr/bin/yt-dlp ...
a následně:
INFO :: Fast Python subtitle fetched and cleaned:
5. Čištění systému (Troubleshooting)
Pokud máte problémy s rychlostí načítání nebo chybami v logu:
Promažte SQLite Cache:
V nastavení doplňku (nebo fyzicky na disku) smažte soubor:
~/.kodi/userdata/DATA--TUBE/TUBE--DATABASE.sqlite
Při aktualizacích Kodi nebo doplňků mohou zůstat v cache staré (rozbité) struktury objektů (viz. chyba CPythonInvoker).
Zkontrolujte js_runtimes:
Ujistěte se, že máte nainstalován pouze script.module.js_runtimes a že tento modul má úspěšně staženou binárku deno pro vaši architekturu (x86_64 / aarch64).
Vypnutí titulků zrychlí start:
Pokud u konkrétních videí (např. hudba) titulky nepotřebujete, jejich vypnutí v nastavení doplňku přeskočí CLI rutinu a video se spustí o cca 1-2 vteřiny rychleji.
code
Code
### Závěrečné shrnutí k tvému systému:
Až půjdeš dělat "pořádek", tvým cílem je smazat z Kodi všechny staré utility, které se snažily stahovat Deno samy (často se to jmenovalo `script.module.deno` nebo to bylo zakopané v `service.yt-dlp`). Nech v systému žít jen `script.module.js_runtimes` a dbej na ten krok s `flatpak override`, protože bez něj ten `flatpak-spawn` do hostitelského systému prostě neprojde a titulky to nevygeneruje.
