<!-- coderabbit-ai-generated:v1 -->

# Rychlá knihovna, widgety AF3 a cache

## Instalace aktualizace

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:db28a2ef9b18526d09b8bfd56975ca2ca6edce6d2713be659ba87ef9fe02910f -->

ZIP změněných souborů rozbal přes stávající složku `plugin.video.tube_er` v addons a restartuj Kodi. <!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:7826886d3e7019299953794a460eccdf1cb5b0a6b6ecd2c1305e7d1d41dd8100 -->

Jde o aktualizační balíček pro existující instalaci, obsahuje také nové moduly. Nastavení zůstává v profilu Kodi. Pomocné soubory a místní knihovna se při prvním použití bezpečně zkopírují pod `userdata/DATA--TUBE`; původní soubory zůstávají k dispozici pro návrat ke starší verzi.

<!-- /coderabbit-ai-generated:v1 -->

### Rychlé zdroje pro widgety Arctic Fuse 3

| Widget | Cesta |
| --- | --- |
| Poslední videa z odběrů | `plugin://plugin.video.tube_er/?action=feed&widgets=true&limit=12` |
| Doporučení | `plugin://plugin.video.tube_er/?action=home_recommendations&widgets=true&limit=12` |
| Pokračovat ve sledování | `plugin://plugin.video.tube_er/?action=resume_widget&limit=12` |
| Místní uložený playlist | `plugin://plugin.video.tube_er/?action=local_playlist&playlistId=ID&widgets=true&limit=12` |

Pokračovat ve sledování použije nedávnou historii a jednu dávku pozic TubeHaus. Nabízí jen videa s rozpoznanou délkou a pozicí pod 90 % a přeskočí živé přenosy. Widget odběrů vykreslí pouze videa ze zadané stránky; přenášená odpověď feedu využívá stávající cache.

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:a1942897169a7951722a83ca648ecaa07eab191ca8bc722dc9139be12ef724c7 -->

## Grafika a kvalita obrázků pro Arctic Fuse 3

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:033cfd051d8922d050c65ce4c9f938519c89128b4cb37bca0e7e547d466ae1a3 -->

V **Nastavení → VIEWTYPES → ARCTIC FUSE 3: OBRÁZKY** jsou nové volby:

<!-- /coderabbit-ai-generated:v1 -->

| Volba | Chování |
|---|---|
| Kvalita obrázků | Automaticky zachová původní preferenci; Vysoká vybere největší nabízený obrázek; Vyvážená cílí na 640 px; Úsporná na 320 px. |
| Místní grafika doplňku | Vynechá vzdálené náhledy i z již uložených metadat. Neovlivní síťové požadavky na samotný seznam nebo přehrávání. |
| Styl plakátů | Výchozí plakáty na výšku používají grafiku doplňku. Volba Náhled obnoví původní širokoúhlý náhled také v poli poster. |
| Obrázek pozadí | Náhled obsahu, jednotné pozadí doplňku, nebo pozadí skinu. Starší vlastnosti fanart se řídí stejnou volbou. |

**Doporučené nastavení pro widgety:** celková kvalita Vyvážená a **Knihovna → Widget uloženého playlistu: kvalita obrázků → Úsporná**. Volba platí pro místní playlisty s `widgets=true`; ostatní widgety používají celkovou kvalitu. Vypnuté náhledy widgetů i celkový režim Místní grafika mají přednost a vynechají dávkové předávání URL místní službě.

Výběr používá pouze URL a rozměry nebo značky kvality, které už server poslal. Pokud nabízí jen jednu URL, doplněk její rozlišení nezmění; když není menší varianta, použije nejmenší dostupnou větší. Nevytváří neověřené maxres adresy a nedělá síťové HEAD kontroly. Obrazové soubory cachuje Kodi; doplněk nezavádí druhou kopii obrazové cache.

Knihovna uchovává omezený seznam dostupných variant ve stejném SQLite úložišti, takže změna kvality nevyžaduje dotaz na server. Starší záznamy s jediným náhledem zůstávají čitelné. Pro získání variant jednou použij **Aktualizovat** na uloženém playlistu. Export/import zachová dostupné varianty.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:0e155077f4a87740c9931e8de694ee7ff585a374c4ba7b0ec909bb94caca3ef4 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:b150476ff7f8c6428e6bf6c50121096616aa7b800af967e2d011f2b45d0240af -->

Náhled videa jde do `thumb`/`landscape`, portrétní grafika do `poster` a čtvercová grafika do `square`; kanály používají ve `square` vlastní avatar. Nový neutrální plakát TUBE.ER nahrazuje u videí nesouvisející plakát SEARCH. Navigační šipky zůstávají vlastní. Konkrétní rozvržení a ořez ovládá skin. Po změně nastavení znovu otevři seznam nebo obnov widget. Konečné sestavení seznamu zachová platné místní náhledy i pozadí; volby jednotného pozadí doplňku a pozadí skinu mají dál přednost. Režim Místní grafika odstraní vzdálené obrázky i z již vyplněných polí hotových položek. Volby vzhledu se při tomto závěrečném kroku čtou jednou pro celý seznam, nikoli znovu pro každé video. Další otevření seznamu použije aktuální nastavení; samostatné volání pomocníka grafiky také zůstává aktuální. V izolovaném testu se pro dokončení 20 položek snížil počet čtení tří voleb ze 60 na 3. Jde o počet volání v testu, nikoli měření doby načítání v Kodi.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:8c69fc68b1a2b3f2e89843ac53437f22281f025d6b78850a1d9ab8715a5f46d1 -->

Existence vlastních místních obrázků a překlad jejich cest `special://` se sdílejí pouze v rámci jednoho vykreslení. Při dalším otevření seznamu se znovu ověří, takže nově vytvořený soubor může nahradit výchozí grafiku a odstraněný soubor se nepoužije. Samostatné volání pomocníka kontroluje aktuální stav; vzdálené URL se kvůli tomu nezkoušejí. Obsah obrazových souborů dál cachuje Kodi; tato kontrola jeho obrazovou cache nevymazává.

Také služba při hromadném převodu videí, playlistů a smíšených výsledků volbu kvality náhledů načte jednou pro připravovaný seznam, až když ji některá položka potřebuje. Prázdné či zcela skryté výsledky ji nečtou. Další seznam i samostatné zpracování položky použijí aktuální nastavení; souběžné a vnořené převody jsou oddělené. V syntetickém převodu 20 videí klesl počet čtení této volby a vytvoření objektu nastavení z 20 na 1 při stejných metadatech a náhledech. Jde o omezení opakované místní práce, nikoli měření doby načítání v Kodi nebo změnu obrazové cache.

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:4cd3fee1dba9bbb355c7e590bb82470da6310c9592bc85d4c6ca2fb1dd1d9533 -->

### Kodi 22 Piers a Python

Běžné video si zachová typ video, film nebo epizoda podle nastavení i tehdy, když jeho název obsahuje například „Next“, „Previous“, „Další“ nebo šipku. Text názvu videa je nepřevádí na navigační tlačítko. Tlačítka Další/Předchozí a správa doplňku zůstávají nehratelnou navigací.

<!-- /coderabbit-ai-generated:v1 -->

Vykreslování používá `ListItem.setArt`, `getVideoInfoTag` a konkrétní settery `InfoTagVideo`. Společný pomocník metadat vynechá chybějící hodnoty `None`, ale zachová nuly. Ověřeno proti [ListItem.h ve větvi Piers](https://github.com/xbmc/xbmc/blob/Piers/xbmc/interfaces/legacy/ListItem.h) a [InfoTagVideo.h](https://github.com/xbmc/xbmc/blob/Piers/xbmc/interfaces/legacy/InfoTagVideo.h). Nepoužívá zastaralé `ListItem.setInfo` ani `ListItem.setCast`.

Testy běžely na CPythonu 3.14.4. Verze Pythonu zabudovaná do Kodi se liší podle platformy; závislost `xbmc.python` v addon.xml označuje Kodi API, nikoli přesnou verzi CPythonu. Kodi ani běžící AF3 nejsou v testovacím sandboxu dostupné, takže skutečný vzhled v instalovaném skinu vyžaduje kontrolu v Kodi. Náhled samotného plakátu není screenshot Kodi.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:612c0887a6dde9950938c3714dedf0d27f6d501e10edded55a26ffd68d5acdfb -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:562164530b68881703e0efc9bb39fb9ba5420324383bd7caff136ffbbf1bce88 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:352de1a808028c9dba0919727e11afe3420a08445e6196ade2923ff2f3055bca -->

## Dialogy správy serveru a úsporný náhled importu

Správa serveru drží původní profil po celou dobu nabídky, výběru souboru, náhledu a potvrzení importu, exportu a vzdáleného ovládání. Změna účtu, serveru, API cesty nebo přihlašovacích údajů akci zruší. Platnost původního profilu ověřuje také služba při zpracování volání, takže zpožděný požadavek nepokračuje v nově zvoleném účtu. Při přepnutí profilu během výběru zařízení nebo odesílání se místní přehrávač automaticky nepozastaví.

Náhled importu nyní zachová platnou cache knihovny a neobnovuje adresář. Stejně se zpracuje odpověď serveru označená jako náhled. Potvrzený import nadále zneplatní uložená metadata a další otevření načte aktuální knihovnu; neúspěšný import platnou cache ponechá. V syntetickém testu 20 náhledů s následným otevřením knihovny nevyvolalo žádné další čtení knihovny ze serveru ani obnovení adresáře. Požadavky na samotné náhledy zůstávají zachované; nejde o měření latence Kodi.

Podporované formáty importu, limit 40 MB, zobrazení náhledu a potvrzení zůstávají zachované. Export používá dosavadní formát zálohy. Výběr zařízení nadále vynechává toto Kodi a řadí TV před ostatní zařízení; odeslání zachovává playlist a čas přehrávání, ovladač dosavadní příkazy a rozsah vlastního posunu.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:832d25df002ad98d96735b262b098290b2018d018c90de130ffef73ba45ed8cf -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:1caf188b775bd76ac114e1fcfc2daf1f2d763045f4337ebb1c48d0af86536caa -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:90fb26196c8653946473069f343047a6f435c9790e30b8409e7973f2b594fd4a -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:5cba3e149b0659f48600ab7c77e83c4038eba6cc266d603fff199c848876b80f -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:3a2092ff36d75a62940f413fe008d6b197789661307bb0c996c16f2653267d29 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:8c2cb3c78d21228c9f84a14dc5f68f70972310d86eb58632c7c0ad6e22bdbd8e -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:ea998822a6d60f0a9098ec4909c874ffdc5625a70ff76992b61d07828bb8739a -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:11195d24910ff6954c076534ee0b6af1429e5ebc6240780e9a32cfcd9da0ba95 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:9a9f3a97ab7e474041deaeada1ed09ec55a0bf1afeac9369f05502db6cb2b435 -->

## Názvy serverových playlistů a odběrů

Chybějící, prázdný nebo `null` název serverového playlistu či odběru se zobrazí jako jeho ID. Stejnou náhradu využije název kategorie při otevření playlistu. Platné názvy včetně češtiny a speciálních znaků zachovávají původní znění. Oranžové formátování, velká písmena, symboly a kontextové akce položek používají dosavadní styl.

Úprava probíhá při převodu odpovědi do položek doplňku. Původní dokument i uložená cache si zachovávají `null`, prázdné hodnoty a další metadata serveru. Dvacet opakovaných otevření každé ze sekcí playlistů a odběrů v testu sdílí jedno načtení knihovny. Playlist zachovává počet, pořadí, opakovaná videa a indexy. Dosavadní omezení ukládací zkratky pro soukromé playlisty i oddělení profilů zůstávají zachovaná. Ověření propojuje skutečnou SQLite cache, serverovou převodní vrstvu a sestavení položek se simulovaným Kodi.

## Předání videa a místní pauza

<!-- /coderabbit-ai-generated:v1 -->

Po úspěšném odeslání na jiné zařízení doplněk před místní pauzou znovu ověří přehrávání videa, jeho ID, cestu původního přehrávaného souboru a aktuální profil. Pokud během výběru zařízení nebo čekání na server začalo jiné video, změnila se cesta nebo přehrávání skončilo, místní příkaz se vynechá. Odeslaný čas i kontext playlistu zůstávají zachované. Dosavadní odeslání s časem nula nadále místní pauzu nevyvolává.

Místní pauza používá výslovné `Player.PlayPause` s `play: false`, stejný princip jako přijímač doplňku. Původní `Player.pause()` je přepínač a už pozastavené video by znovu spustil; toto chování potvrzuje [oficiální zdroj Kodi](https://raw.githubusercontent.com/xbmc/xbmc/master/xbmc/interfaces/legacy/Player.h). Parametr výslovné pauzy je součástí [schématu JSON-RPC Kodi](https://raw.githubusercontent.com/xbmc/xbmc/master/xbmc/interfaces/json-rpc/schema/methods.json).

Pokud po přijatém odeslání nelze přečíst místní stav nebo místní příkaz selže, zůstane dostupný ovladač cílového zařízení. Chyba místní pauzy se nepředstírá jako neúspěšné odeslání a diagnostika neobsahuje přehrávací URL. Změna profilu zruší následující místní příkazy a dialogy. Ověření používá stavový simulátor Kodi a mění stav během výběru i odpovědi serveru; živé předání mezi zařízeními zde ověřené není.

## Příprava náhradních popisků a grafiky

<!-- /coderabbit-ai-generated:v1 -->

U videí s uvedeným kanálem se již nepřekládá nepoužitý náhradní název kanálu při každém přístupu. Složky s vlastní grafikou zbytečně nepřipravují obecnou grafiku doplňku. Vyhledávání AF3 nepřekládá náhradní název videa, když server název už vrátil. Chybějící hodnoty dál využívají původní náhrady; explicitní prázdné hodnoty a `null` zachovávají dosavadní význam. Náhradní překlad zůstává čerstvý při dalším použití, nevzniká globální cache jazyka.

Porovnání stejného výstupu před úpravou a po ní v simulovaném Kodi: seznam 200 videí odstranil 1 000 překladů nepoužitého názvu kanálu, 20 složek odstranilo 20 příprav nepoužité grafiky a 20 zobrazených výsledků AF3 odstranilo 20 překladů nepoužitého názvu videa. Popisky, obrázky, informace, kontextové nabídky, titulky a navigace zůstaly stejné. Počet načtení výsledků a dávek náhledů AF3 zůstal jeden a jeden. Jde o počet odstraněných operací, nikoli o měření rychlosti živého Kodi nebo serveru.

## Výpadek textů skladeb a seznamu zařízení

<!-- /coderabbit-ai-generated:v1 -->

Nedostupný seznam zařízení se již nezobrazuje jako úspěšně načtený prázdný seznam. Chyba služby se ohlásí jednou; chybný formát odpovědi se odmítne před výběrem zařízení nebo odesláním příkazu. Platný prázdný seznam dál zobrazí dosavadní upozornění. Chybějící, prázdný nebo `null` název zařízení využije jeho ID, přičemž TV zůstávají první a toto Kodi se vynechává. Původní odpověď serveru se nemění.

Stejné rozlišení platí pro texty skladeb: chyba nebo neúplná odpověď neotevře dialog „nenalezeno“. Platný prázdný text i filtrování jednotlivých řádků zachovávají dosavadní chování. Platné texty dál využívají existující cache; chybná odpověď nebrání novému pokusu. Změna profilu ruší zpožděné dialogy i příkazy. Ověření používá simulovaný server a Kodi rozhraní se skutečnou SQLite cache.

## Dokončení serverové zálohy

<!-- /coderabbit-ai-generated:v1 -->

Export serverové knihovny nejprve připraví JSON a zapíše jej do dočasného souboru ve zvolené složce. Výsledný `.json` se zveřejní přejmenováním až po úspěšném zápisu a zavření. Chyba otevření, zápisu, zavření nebo přejmenování se nehlásí jako hotová záloha; doplněk se pokusí dočasný soubor odstranit. Cílové umístění musí podporovat přejmenování přes Kodi VFS. Formát `tubehaus-backup`, UTF-8 a obsah zálohy zůstávají zachované. Název stále začíná `ZMRD|HAUS-` a obsahuje čas; nová náhodná přípona rozlišuje i dva exporty se stejným časovým údajem.

Změna účtu nebo přístupového nastavení před zveřejněním souboru akci zruší. Pokud se profil změní až po dokončeném přejmenování, platná dokončená záloha zůstane zachovaná a novému profilu se nezobrazí potvrzení. Ověření používá skutečné dočasné soubory s nasimulovaným rozhraním Kodi VFS a chybami operací; není potvrzením chování všech síťových úložišť ani živého Kodi.

## Vadná adresa jednoho náhledu

<!-- /coderabbit-ai-generated:v1 -->

Dávkové předání náhledů zpracovává každou adresu samostatně. Poškozený zápis adresy, například neplatný port nebo IPv6, vynechá jen příslušný obrázek. Ostatní náhledy na stránce si zachovají své pozice a zůstanou dostupné. Položka bez použitelného náhledu využije místní grafiku doplňku.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:1cd6419c5cd7b20b7a8077bd735e8786609c88c596eabfd542d5a11ea7ac455c -->

Platí pro dávkové náhledy vyhledávání, místní Knihovny i dalších nabídek využívajících stejnou službu. Jedna stránka dál potřebuje jednu dávku do 200 adres; samotný převod adres nestahuje obrázky ani neopakuje požadavky. Skutečný výpadek služby dál využívá běžnou náhradní grafiku.

Stejná zásada platí při normalizaci obnovy, importu a exportu místní Knihovny: neplatný zápis IPv6, adresy nebo portu vynechá pouze vadný volitelný náhled. Další obrázky stejného videa i ostatní videa zůstanou zachované, včetně pořadí a opakovaných skladeb. Platné IPv6 adresy, porty, velikosti i volba kvality se zachovávají. Export staršího vadného odkazu nepřepisuje původní databázi.

Kontroly ID videí, délek, úplnosti stránek, velikostních limitů a atomického uložení zůstávají přísné. Vadná podstatná data dál odmítnou celou obnovu či import a zachovají předchozí uložený stav. Chybný JSON nebo jiné poškození databáze se tím nezakrývá.

<!-- /coderabbit-ai-generated:v1 -->

## Úsporná příprava grafiky a údajů o kanálu

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:7d9f5e00ba46db322d5be32fd902d7eaba73286194a89bd623d502604a970d6f -->

Během přípravy jednoho seznamu doplněk sdílí volby grafiky, nastavení „kanál jako studio“ a překlad popisku role kanálu. Platí to pro běžné položky, místní Knihovnu, přípravu její fronty a stránky serverové hudby. Každý kanál nadále dostává vlastní metadata. Další seznam i samostatná položka čtou aktuální nastavení; vnořené a souběžné operace mají oddělené hodnoty. Neúspěšné čtení se neukládá.

Stejné sdílení používá společný pomocník generovaných front: rádio, doporučení, celé serverové playlisty i přehrání serverové hudby. Při izolovaném porovnání skutečného pomocníka na 20 syntetických položkách kleslo čtení čtyř společných voleb z 81 na 5 a překlad role kanálu z 20 na 1; metadata, grafika a pořadí položek byly shodné. Další příprava má vlastní aktuální nastavení a při zrušení či chybě se příprava zahodí. Dávky předávání obrázků zůstávají nejvýše po 200 URL. Jde o počty místních volání, nikoli měření času v Kodi nebo snížení počtu požadavků na server.

<!-- /coderabbit-ai-generated:v1 -->

Závěrečná kontrola grafiky před předáním seznamu Kodi čte čerstvou politiku. Přepnutí na „jen místní obrázky“ se proto uplatní i během přípravy položek. Zdroj titulků a dynamické podmínky Kodi zůstávají čtené samostatně. Tato optimalizace nevytváří cache obrázků na disku.

Místní měření počítá čtení kvality obrázků, stylu plakátu, pozadí, mapování kanálu na studio a popisku role kanálu:

| Scénář | Počet položek | Čtení před → po |
| --- | --- | --- |
| Běžný seznam / widget | 20 | 103 → 8 |
| Widget místní Knihovny | 20 | 104 → 9 |
| Výsledky serverové hudby | 20 | 123 → 9 |
| Příprava uložené fronty Knihovny | 65 | 326 → 6 |

Jde o počet volání rozhraní nastavení a lokalizace v místních scénářích se skutečnými metodami doplňku. Sedm porovnaných scénářů zachovalo stejné výsledné obrázky, metadata, kontextová menu a cesty jako původní kód. Měření neurčuje dobu vykreslení skutečného Kodi/AF3.

## Jedna obnova po změně knihovny

<!-- /coderabbit-ai-generated:v1 -->

Úspěšná úprava knihovny nyní vyvolá jednu obnovu seznamu a jedno zneplatnění příslušné cache. Nativní API provádí zneplatnění ještě před návratem odpovědi; služba znovu nemaže stejná data. Přímé vymazání cache i ochrana proti uložení staré rozpracované odpovědi zůstávají zachované. Veřejné katalogové stránky si nadále ponechávají vlastní dobu platnosti.

Místní ověření používá skutečné příkazy SQLite a simulovanou obnovu, která znovu načte seznam účtu. Pro 20 úspěšných akcí:

| Scénář | Mazání příslušné cache | Obnovy seznamu | Následné GET pro seznam |
| --- | --- | --- | --- |
| TUBEHAUS: odebrání videa | 40 → 20 | 40 → 20 | 20 → 20 |
| TUBEHAUS: vytvoření playlistu | 40 → 20 | 20 → 20 | 20 → 20 |
| INVIDIOUS: vytvoření playlistu | 40 → 20 | 40 → 20 | 40 → 20 |

Počet odeslaných změn zůstává 20. U odebrání videa zůstává také 20 oznámení o úspěchu. Výslovně odmítnutá operace (`ok: false`, ve starším adaptéru `success: false`) nevymaže cache a neobnoví seznam. Potvrzený import se svou odpovědí obsahující počty položek zůstává podporovaný; jeho náhled data nemění. Tabulka měří počet místních volání a simulovaných HTTP požadavků, nikoli dobu vykreslení skutečného Kodi/AF3.

## Úpravy vlastních a veřejných playlistů

<!-- /coderabbit-ai-generated:v1 -->

V režimu TUBEHAUS se odebrání videa nabízí ve vlastních playlistech `HP…` a seznamech Likes / Dislikes / Watch later. Veřejné playlisty a mixy YouTube si ponechávají přehrávání a odeslání na zařízení; neplatný příkaz k úpravě se neposílá. Kontrola je také ve službě doplňku pro dříve uložené zkratky. Smazání celého playlistu vyžaduje vlastní `HP…` a přesný tvar příkazu; neúplná cesta k videu nesmí spadnout do smazání playlistu. Dosavadní autentizované úpravy INVIDIOUS zůstávají zachované.

## Změna účtu během úprav a ukládání historie

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

Vytvoření, přejmenování a smazání playlistu i výběr cílového playlistu po svých dialozích zkontrolují původní profil. Přepnutí serveru nebo účtu, změna API cesty či přihlašovacích údajů přípravu zruší. Totéž platí při dohledávání metadat před přidáním videa do playlistu, Likes/Watch later/Dislikes a před zápisem historie přehrávání. Původní metadata se nepoužijí k následnému zápisu v nově zvoleném profilu.

Nativní klient navíc ověřuje svůj profil před přihlášením a před síťovým odesláním, také po obnovení přihlášení. Zápisy po chybě přihlášení automaticky neopakuje. Běžné chyby právě používaného účtu se nadále zobrazují; opožděná odpověď původního účtu neobnovuje adresář nového profilu.

Již odeslaná operace může být na serveru dokončena; přepnutí profilu ji zpětně nevrací. Interval ukládání historie, opakované využití metadat, náhradní zápis samotného ID při chybějících metadatech a dosavadní pravidla cache po úspěšné či neúspěšné změně zůstávají zachované.

## Playlisty účtu a odběry: společná cache a aktuální profil

<!-- /coderabbit-ai-generated:v1 -->

Seznam playlistů účtu a odběrů TUBEHAUS používá společnou krátkodobou cache knihovny. Platí **Cache serverových dat**, její dosavadní výchozí doba 5 minut, hodnota 0 pro vypnutí a hlavní přepínač cache. Ruční obnovení načte čerstvá data. V syntetickém testu 20 opakovaných otevření obou sekcí potřebovalo dohromady jediný požadavek na knihovnu; nejde o měření rychlosti Kodi.

Kodi už pro tyto dvě sekce nepoužívá vlastní diskovou cache adresáře. Každé otevření tak projde kontrolou aktuálního profilu, zatímco platná metadata se dál čtou z cache doplňku. Změna serveru, účtu, API cesty nebo přihlašovacích údajů během načítání či přípravy seznamu výsledek zruší. Opožděná chyba původního účtu nevyvolá hlášení v novém účtu. Stejnou ochranu opožděných chyb používá nativní feed, hudba, témata, export a seznam zařízení. Export ani seznam zařízení tím nezískávají novou cache.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:dbadb274ac3b48f8cc8fe5323a626bc9a7594cb33e5c528f3b3534494ec998f8 -->

Odběry připravují kanály hromadně se společnou volbou kvality náhledů. Syntetický převod 20 kanálů snížil počet čtení této volby z 20 na 1 při zachování všech metadat a pořadí. Další otevření použije aktuální nastavení. U staršího backendu zůstávají původní doby cache playlistů a odběrů; neplatné seznamy se nezobrazují jako úspěšně načtený částečný obsah.

Seznamy playlistů účtu a odběrů v původním režimu se SID rozlišují také **API cestu**. Po přepnutí této volby se načtou data z vybraného API. Při návratu k původní cestě lze znovu použít její platná data. Ruční obnovení přepíše jen seznam aktuální cesty; běžné mazání cache po úpravě knihovny tohoto režimu dál zasahuje všechny její cesty. Staré záznamy bez API cesty se jednorázově načtou znovu. Playlisty mají dál životnost 1 hodinu, odběry používají nastavenou cache kanálů. Sdílená nativní knihovna TUBEHAUS se tím nemění.

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:e0fe0fe60df95ef57b8cdcde5503b2db0b7d4b1db719fafef840f57f19ca04b4 -->

## Příprava položek a kontextových nabídek

Při jednom vykreslení seznamu se společné hodnoty načtou až podle potřeby a použijí pro všechny položky: typ backendu, nastavení přihlášení a nabídek, typ obsahu a rozbor adresy seznamu. Další otevření znovu přečte aktuální nastavení. Samostatná příprava položky při přehrávání si hodnoty mezi voláními nedrží. Vnořené a souběžné seznamy mají vlastní hodnoty; chyba vykreslení je nezachová pro další seznam.

V řízeném testu 20 videí klesl počet zjištění backendu ze 100 na 1 (čtení čtyř konfiguračních hodnot ze 400 na 4), rozbor stejné adresy z 20 na 1 a čtení každé společné volby z 20 na 1. Obsah položek a nabídek byl porovnán s původní verzí pro pět scénářů TUBEHAUS a režimu se SID. Jde o počet místních volání v syntetickém testu, nikoli měření rychlosti Kodi/AF3 nebo serveru.

Dynamické podmínky Kodi a volba zdroje titulků se nadále vyhodnocují pro každou položku. Změna zdroje či jazyka titulků nezůstane uvězněná v této optimalizaci. Samotné akce z kontextové nabídky dál používají aktuální kontroly serveru a účtu.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:0eb8de08eb4f464249b4e797a227791e36744add1d3f32776d3524a3dbea3739 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:a98848674e1d99404859c35cae0427b19a783dbd3bca66ac9d0d5388fb0aecf7 -->

## Úsporný hlavní seznam místní Knihovny

Osm popisků akcí a šablona počtu položek se připraví až pro první playlist a sdílejí se pouze během aktuálního zobrazení. Každý playlist má vlastní seznam nabídky i příkazy se svým ID; jejich úprava neovlivní jiný playlist. Další otevření načte aktuální překlady, prázdný widget tyto šablony vůbec nepřipravuje. Barvy, symboly, pořadí akcí a metadata zůstávají stejné.

Izolované porovnání skutečného zobrazení 20 playlistů nad místní SQLite databází snížilo překlady akcí ze 160 na 8, překlad šablony počtu z 20 na 1 a formátování nabídek z 20 na 1. Výstupy byly shodné a počet kontrol konfigurace zůstal 3. Jde o počty místních volání, nikoli měření doby načítání v Kodi nebo požadavků na server.

Hlavní seznam i stránka playlistu drží celou konfiguraci zvolenou při otevření. Její změna během čtení databáze, převodu náhledů nebo přípravy položek zahodí starý výsledek před předáním Kodi, včetně režimu widgetu. Nové otevření po změně hesla či relace dál použije tutéž místní Knihovnu daného účtu. Převod náhledů zůstává oddělený od stahování obrázků a obnova dat je stále výslovná akce.

## Příprava přehrávání z místní Knihovny

<!-- /coderabbit-ai-generated:v1 -->

Přehrání uloženého playlistu drží celou konfiguraci zachycenou při spuštění. Ověří ji po čtení místní databáze, před a po dávkách obrázků nejvýše po 100 položkách a po zavření průběhového dialogu. Změna serveru, účtu, API cesty, hesla nebo relace přípravu zruší a dosavadní fronta zůstane zachovaná. Zrušení dialogu během přípravy obrázků se zachytí před vytvořením další položky. Již odeslaný požadavek může doběhnout.

Kontrola celé konfigurace probíhá na hranicích operací, nikoli u každé skladby. Místní data zůstávají dostupná pod dosavadní identitou serveru a účtu; změna hesla či relace nevytváří novou Knihovnu. Chyba čtení nebo přípravy po změně konfigurace se nezobrazí novému profilu, běžná chyba aktuální operace se dál hlásí. Pořadí, náhodné přehrání a uložení dat se nemění.

## Rychlý widget z místního playlistu

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

1. Otevři **KNIHOVNA** a přidej veřejný playlist nebo playlist dostupný odkazem z YouTube / YouTube Music. Při přidání se uloží metadata. Importované TXT/M3U seznamy nejdřív ručně aktualizuj.
2. V kontextovém menu playlistu zvol **Zobrazit odkaz pro widget**. Nový odkaz obsahuje `widgets=true`. Alternativně v nastavení Knihovny otevři **Otevřít uložené playlisty pro widgety**; podřízené složky režim zachovají.
3. Nastav odkaz jako vlastní cestu widgetu v Arctic Fuse 3:

```text
plugin://plugin.video.tube_er/?action=local_playlist&playlistId=PL_TVOJE_ID&widgets=true
```

`PL_TVOJE_ID` nahraď skutečným ID uloženého playlistu. Pro různé widgety lze připojit `&limit=12`, případně `&page=2`; velikost je omezená na 1–200 videí. Běžné procházení bez `widgets=true` používá 50 videí na stránku a tlačítko Další.

V nastavení jsou **Widget uloženého playlistu: počet videí** (výchozí 20) a **náhledy**. Vypnutí náhledů použije grafiku addonu a vynechá předávání obrázků službě. Se zapnutými náhledy může Kodi stahovat obrázky; metadata widgetu se čtou z místní SQLite. Widget nepřepisuje pohled domovské obrazovky.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:40aed3543acefbf9ff7915fbc4e4d5e4005544a689d93b483af652b220b30697 -->

Místní kopie se obnovuje výslovnou akcí **Aktualizovat**. Procházení ani widget nespouští aktualizaci na pozadí. Změny se zapisují atomicky; neúplná či zrušená aktualizace zachová uložený obsah. Soukromé seznamy účtu, Likes/Watch later a automatické mixy se tímto mechanismem zatím neukládají. Knihovna je oddělená podle zvoleného serveru/účtu a nepodléhá časovému mazání API cache.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:55bb11fae0697cb845723333f890efc944e4244c52dbc18dbed842ef9a0af33a -->

Během aktualizace se používá jediná zachycená konfigurace serveru. Změna serveru/účtu během načítání výsledek zahodí a uložený obsah ponechá. Také příprava přehrávání místní kopie ověří profil před každou dávkou náhledů a před změnou fronty. Zrušení u velkého playlistu se kontroluje před vyžádáním další dávky obrázků. Ověření profilu se neprovádí zvlášť pro každé video. Procházení a widgety navíc kontrolují profil před čtením místní databáze, po čtení a přípravě náhledů a před předáním hotového seznamu Kodi. Při přepnutí účtu během načítání vrátí prázdný seznam místo položek původního účtu. Neplatný nebo chybějící odkaz na widget zachová režim widgetu i při prázdném výsledku.

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:8ba0f099350203491afbff3e801abb5150afc05ae79c93e116308658b97c0930 -->

## Zkratky kontextového menu

U podporovaných veřejných playlistů v procházení/hledání je **Uložit do místní knihovny**. Odkaz a název se předají automaticky; po potvrzení názvu se spustí explicitní načtení snapshotu. Již uložený playlist se touto akcí nepřepisuje; použij jeho **Aktualizovat**. Nabídka se nezobrazuje pro nativní soukromé seznamy účtu ani automatické mixy. Sestavení nabídky nevolá server.

U videí místního playlistu, včetně widgetu, kontextové menu nabízí přehrání celého uloženého seznamu, náhodné pořadí, ruční aktualizaci a zobrazení odkazu pro widget. Přehrání vychází z celé uložené kopie playlistu, bez ohledu na limit položek widgetu.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:296db241837828b65480d01dc50d25b0ee1bb219ab5224c308d351af705fe587 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:2b4e50446f30f92188d3f1906597ab2f0b7c709c942ac56d3fa84c0baef19937 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:c5ee3b07c2c137a952ec0d5720798d2599e0a8b2fb713af2033e5dfa34cca0ce -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:87eb7f895be5dfb15f0bb6a0d35e7d107037fd61b893343e1bf650ca542f731e -->

## Uložená rádia bez nového hledání

Nově generované rádio, výběr ze zásobníku stylů a doporučení podle videa drží původní konfiguraci také během nastavení, dialogu, získávání výsledků a přípravy fronty. Přepnutí serveru, účtu, API cesty nebo přihlašovacích údajů přípravu zastaví. Doporučení se ve službě žádají s ověřením původní konfigurace. Pokud se profil změní až po skutečně úspěšném zahájení přehrávání, výsledek zůstane úspěšný, ale původní výběr se neuloží do cache nového profilu. Volitelný zápis ověřuje vlastníka před načtením souboru i po přípravě dat; chyba této cache dál nepokazí úspěšné přehrávání. Dosavadní hudební filtry, pořadí výběru a nejvýše dva opakované vstupní dialogy doporučení zůstávají zachované.

<!-- /coderabbit-ai-generated:v1 -->

V kontextovém menu tří hlavních tlačítek rádia je **Uložená rádia**. Stejnou volbu najdeš v **Nastavení → Databáze a cache → Správa playlistů rádia**. Vyber dříve vytvořený seznam podle první skladby, počtu položek a času uložení; nejnovější je nahoře. Přehrává se jeho uložené pořadí. Zrušení dialogu ponechá frontu přehrávání beze změny.

Volba používá místní ID a názvy skladeb, nevyvolává nové hledání ani stahování metadat. Samotné přehrávání dál používá zvolený server a běžný resolver včetně nastavení titulků. Původní tlačítka generují nové rádio; mixy nativního hudebního API TUBEHAUS se do této cache automaticky nepřidávají.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:f44e5cacc83411baab955af28d066880ac54225db9c8e50428831ede7e8a5328 -->

**TTL expirace rádia** určuje dostupnost uložených výběrů v rozsahu 1–168 hodin, výchozí 1. Vypršené položky se odstraní při práci s touto cache, jedním společným zápisem. Čtení platných položek nezapisuje. **Maximální počet playlistů** má rozsah 1–50, výchozí 20; snížení se uplatní při příštím uložení rádia a zachová právě ukládaný seznam. **Povolit cache rádia** vypne ukládání i tuto nabídku přehrání, bez mazání stávajících souborů. Cache patří vybranému serveru/účtu; změna účtu během výběru přehrání zruší. Trvalé playlisty v KNIHOVNĚ mají vlastní úložiště a touto expirací se nemažou.

Výběr uloženého rádia a příprava jeho fronty drží celou původní konfiguraci. Změna serveru, účtu, API cesty, hesla nebo relace při čtení místní cache, v dialogu i při přípravě obrázků či položek přehrání zruší. Dosavadní fronta zůstane zachovaná; opožděná chyba původního čtení se nově zvolenému profilu nehlásí. Přihlášení a úložiště cache si dál zachovávají dosavadní oddělení: změna přihlašovacích údajů nevytváří nový soubor uložených rádií pro tentýž účet.

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:9f7b06d811aac263dc0b41c3ccbd4a2eca514c28c554437ab82b99f7e6455651 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:02747090037fade8b0e2efa2298e749b04dc78791a788e0b91614c7223a556bb -->

## Přehrávání celého playlistu

Příprava serverového playlistu nebo aktuální dávky mixu drží konfiguraci zvolenou při spuštění. Změna serveru, účtu, API cesty, hesla nebo relace během dialogu, načítání či přípravy položek akci zruší a dosavadní fronta zůstane zachovaná. Také místní služba před zpracováním čekajícího požadavku ověří původní konfiguraci. Chyby z již zrušené či nahrazené operace se nezobrazují novému profilu; již odeslaný požadavek tím nelze vzít zpět. Uložená Knihovna zůstává při změně přihlašovacích údajů dostupná pod dosavadní identitou účtu.

<!-- /coderabbit-ai-generated:v1 -->

**Přehrát playlist** a **Přehrát náhodně** načtou celý konečný seznam, nezávisle na počtu položek pro procházení. Nejprve se načtou a ověří všechny stránky, potom se připraví položky Kodi. Teprve poté se změní fronta. Náhodné pořadí se vybírá z celého výsledku.

Průběh lze zrušit. Zrušení, změna účtu/serveru během přípravy, chyba další stránky nebo chyba vytvoření položky ponechá současnou frontu beze změny. Limity jsou 10 000 videí a 200 stránek. Odpověď musí obsahovat úplný počet a navazující indexy; chybějící či nepřístupná videa, mezery v indexech a změna počtu během načítání mohou přípravu zastavit. V takovém případě se nespustí jen část seznamu.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:f74a6434ec071c283186767dada26afb2ec4cb7c032fbe62ad388a177b1410a7 -->

Soukromé seznamy účtu se žádají hromadně a neposílají se do veřejného yt-dlp fallbacku. Veřejné seznamy se načítají po nejvýše 100 položkách s dosavadní cache a veřejným yt-dlp fallbackem; i fallback musí vrátit úplná data. Automatické mixy `RD…` nemají pevný konec a nadále přehrají aktuální dávku. Běžné procházení a widgety tím nezískávají žádné přednačítání celého seznamu.

### Přijímač Odeslat na TV: bezpečná příprava fronty

Při přijetí playlistu přijímač také ověří úplný počet videí, jejich ID a navazující indexy před zahájením přehrávání. Opakovaná stránka, změna počtu, nedostupná další stránka nebo poškozená položka přípravu zastaví. Platí limit 10 000 videí a 200 stránek. Všechny položky Kodi se připraví před vymazáním současné fronty; chyba vytvoření položky ji ponechá beze změny.

Změna serveru nebo účtu během stahování či přípravy výsledek zruší. Kontroluje se celá konfigurace profilu, také změna přihlašovacích údajů. Při přípravě velké fronty se profil kontroluje po dávkách nejvýše 200 položek a znovu před změnou fronty. Nepřístupný seznam se nenahradí veřejnou extrakcí yt-dlp.

Soukromé seznamy se načítají hromadně, bez dohledávání názvů každého videa. Syntetický test skutečného klienta TubeHaus API s vypnutou cache a 5 000 videi snížil počet čtení z 50 na 1 a zachoval úplnou frontu. Veřejné seznamy nadále používají stránkové čtení po 100 položkách. Po ověření se přehrává od požadovaného videa; není-li v platném seznamu, přehraje se samostatně. Opakovaný výskyt stejného videa na jiné pozici se zachová.

Čas spuštění a označení požadavku pro vzdálené ovládání zůstávají zachované i při přechodu na další video. Jejich propojení pokrývá syntetický test skutečného řadiče přijímače a přípravy Kodi fronty. Živé ovládání a přehrávání v Kodi nebyly v tomto prostředí ověřeny.

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:f8035db4a963ecf88d4866925f95c993ceedc0ad697c5304a89d3bec3b160b4b -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:cf0c1b2f4f313b4651908be491a9f4964d6d42060b3beaee225857328dae08b5 -->

## Méně čtení disku při přípravě titulků

Při sestavování seznamu běžných videopoložek v režimu titulků **Automaticky** se názvy starších místních souborů titulků načtou a zaindexují jednou pro celý seznam. Kontrola údajů složky zachytí její změnu a vyvolá nové načtení. Index se po dokončení seznamu nebo chybě zahodí; další otevření seznamu i samostatná příprava přehrávání čtou aktuální obsah.

Výběr jazyka, preference automatických CZ titulků, anglický fallback a kontrola existence vybraného souboru se dál provádějí pro každé video. Změna jazyka nebo zdroje nepřebírá dříve vybranou stopu. Volby **Pouze server**, **Pouze YouTube** a **Vypnuto** tuto cestu místních souborů nadále vynechávají. Neskladují se zde texty titulků ani jejich síťové URL a nevznikají nové požadavky na server.

V izolovaném testu se při přípravě 20 videí snížil počet průchodů stejnou složkou z 20 na 1 se zachováním všech přiřazených titulků a pořadí videí. Jde o počet souborových operací, nikoli měření rychlosti v Kodi.

## Cache veřejných playlistů a návrat mezi stránkami

<!-- /coderabbit-ai-generated:v1 -->

Veřejné playlisty používají oznámený celkový počet videí, pokud odpovídá vrácené stránce. Přesně zaplněná poslední stránka tak nenabízí další prázdnou stránku; kratší stránka může pokračovat, když server hlásí další videa. Bez použitelného celkového počtu zůstává dosavadní odhad podle velikosti stránky.

Platná prázdná odpověď na konci seznamu se uloží do cache a nespouští yt-dlp. Chyba, neplatný tvar odpovědi nebo prázdná stránka před oznámeným koncem nadále používá veřejný fallback; neúspěšný výsledek se neukládá. Soukromé seznamy tímto fallbackem neprocházejí.

**Obnovit playlist** zneplatní všechny uložené stránky a velikosti aktuálního veřejného playlistu v daném jazyce, včetně dřívější dávky pro přehrání celého seznamu. Ostatní playlisty a jazyky si cache ponechají. Nový formát klíčů odděluje jazyk odpovědi a při prvním použití znovu načte staré záznamy; životnost a hlavní přepínač cache zůstávají podle nastavení.

Historie navigace rozlišuje první stránku od indexu 50 a převádí číselné URL parametry do jednotného tvaru. Návrat na navštívenou stránku odstraní její dřívější následující větev; opakované načtení téže stránky zachová odkaz Předchozí a znovu nezapisuje nezměněný JSON. Stejně se chovají stránky feedu/hledání i neprůhledné tokeny kanálů. Starší uložené číselné řetězce zůstávají použitelné.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:40d42710f7b5be5c759e3979c420c57f04a88ff9cd31d20a6f6b7f1e7d910c43 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:e781b25955ca9df65efbdf3b1cf4512d340a9a9356eef810ae19622100fccdd9 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:e91a11f2fe1dbdcb5a540f6dbcdedd194112aa918e2dcf20d519162d23ffb8b0 -->

## Rozpracované seznamy při změně serveru

Populární, Trendy, záložky kanálů a veřejné playlisty během načítání kontrolují, zda stále platí původní server a účet. Změna profilu zruší výsledek místo spojení videí jednoho profilu s metadaty druhého nebo zápisu do jeho nově vytvořené cache. Po zjištěné změně se nespouští ani následné načtení názvu kanálu nebo náhradní extrakce veřejného playlistu. Platí to také pro playlist načítaný pro celou frontu či místní Knihovnu.

Cache těchto seznamů navíc rozlišuje **API cestu**. Její změna při stejném účtu tak nepoužije stránky z původního API. Ruční obnovení kanálu nebo veřejného playlistu zasáhne jen aktuální API cestu; při návratu lze znovu použít dosud platné stránky původní cesty. Nový formát klíčů jednorázově obnoví starší záznamy. Doby platnosti, přepínače cache, stránkování a pravidla náhradního načítání soukromých playlistů zůstávají zachované.

## Populární a Trendy: obnova po chybné odpovědi

<!-- /coderabbit-ai-generated:v1 -->

Seznamy nejprve ověří tvar odpovědi a převod videí a teprve potom ukládají původní data do cache. Chybný záznam ze starší cache vyvolá nové načtení; chyba čtení nebo zápisu cache nezablokuje funkční odpověď serveru. Neplatná odpověď se neukládá jako úspěšný částečný seznam. Prázdná odpověď je platná a může se znovu použít bez dalšího požadavku.

Při výpadku se kořen Trendů nehlásí jako úspěšné načtení obsahující jen složky kategorií. Platný prázdný seznam se zobrazí správně, v kořeni Trendů včetně kategorií. Životnost dál řídí obecná cache a její hlavní přepínač. Pořadí videí a volba kvality náhledů se zachovávají; při použití cache se znovu připraví aktuální místní adresy obrázků.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:bae82062514230240a1c85262c448c204078cc0e84124ca55d18e51c58a5c3dd -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:e6b58cc7b34fe1a5d90c00abcb2b8c23286f9170a00286d6c989cc8239674448 -->

## Video bez názvu

Pokud server nebo yt-dlp neposkytne použitelný název, položka videa zobrazí jeho ID. Platné názvy, diakritika, formátování i označení živého vysílání se zachovávají. Chybějící název živého videa nepřeruší sestavení zbývajících položek seznamu; do textových polí Kodi se předávají řetězce. Jde pouze o zobrazení, původní metadata a cache se nemění a nevzniká další dotaz na server.

## Chybné položky kanálů a veřejných playlistů

<!-- /coderabbit-ai-generated:v1 -->

Kanály ověřují tvar položek a převádějí je pro zobrazení před zápisem původní odpovědi do cache. Neplatný typ položky či ID a chyba převodu metadat se neukládají; při poškozeném starším záznamu se zkusí server znovu. Převod každé stránky proběhne jen jednou při načtení a znovu při čtení cache, aby se uplatnila aktuální volba skrývání mixů a kvality náhledů.

Veřejný playlist s neplatnými položkami používá dosavadní náhradní načtení. Pokud selže i ono, neplatná stránka se neuloží. Ověření původních dat nevytváří náhledy ani metadata pro Kodi u celé fronty. Prázdná místa a položky bez ID zůstávají v původní odpovědi pro správné počítání pozic; při zobrazení se dál vynechávají. Soukromé playlisty se do veřejné náhradní extrakce neposílají.

## Kanály: přesnější cache a ruční obnovení

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

V kontextovém menu kanálu i kanálu z odběrů/feedu je **Obnovit kanál**. Akce otevře jeho první stránku s čerstvými daty a znovu načte název i dostupné záložky. Vymaže cache všech záložek a jejich stránek jen pro daný kanál, aktuální jazyk a region. Ostatní kanály a jazykové/regionální varianty si uložená data ponechají.

Stránky Videos, Shorts, Streams a Playlists rozlišují kanál, jazyk, region, záložku i skutečné předané parametry včetně řazení a pokračovacího tokenu. Stejné parametry v jiném pořadí používají stejnou cache. Prázdný počáteční token je stejný jako chybějící token; neprázdné tokeny zůstávají beze změny.

Platný prázdný seznam se ukládá, chybová či neplatně sestavená odpověď se neukládá a nehlásí se jako úspěšná prázdná stránka. Platí dosavadní nastavení **TTL kanály** a hlavní **Povolit cache**. Nový formát klíčů při prvním použití znovu načte starší cache. Běžné otevření nepřidává dotazy; pokračovací stránka nepřednačítá složky záložek. Při nedostupnosti seznamu videí se nevykreslí neúplný kořen obsahující jen složky.

## Stránkování playlistů

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

Při převodu videí pro zobrazení zůstává zachovaný název a obsahový typ playlistu i odkazy Předchozí/Další. Navigace zachovává ID playlistu, velikost stránky a cílový index. Každá stránka vyžádá pouze svůj obsah; oprava nepřednačítá celý playlist. <!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:0cc1601caa972767739c2b922b8320d9725afb87305a41131876af4e6057f0fe -->

Stejný převod zachovává kategorii i u dalších seznamů doplňku. Při uzavření adresáře zůstane obsahový typ podle nastavení zobrazení: Videos, Episodes nebo Movies, složkové seznamy používají odpovídající typ a AF3 multisearch Videos.

<!-- /coderabbit-ai-generated:v1 -->

## Logika stránek a regionální cache

<!-- /coderabbit-ai-generated:v1 -->

Feed načte data i při přímém otevření druhé či další stránky po startu služby. Vrací pouze požadovaný výřez seznamu a nekopíruje zbývající videa. Odkazy na první stránku mohou vynechat index/page.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:9b92787ff0a4ef487fcd11836cc90eec6b0af1d19b5ae531ea31530c9582b63d -->

Cache Trendů/Populárních rozlišuje parametry, jazyk a region. Stejně tak hledání AF3 odděluje regionální výsledky; platný prázdný výsledek se ukládá, aby se tentýž neúspěšný dotaz neopakoval při každém načtení widgetu. Změna formátu klíčů jednorázově obnoví starší cache. Chyby serveru se neukládají jako prázdný úspěšný výsledek.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:2f8306add48ea3f1ec3e08e0b37511ee2c06b68b1a9b4e0b7b2f7582936b4146 -->

Hledání pro AF3, rádio a náhradní přehrání používá stejná ověřená data při prvním načtení i při čtení cache. Neplatná odpověď nebo poškozený záznam nebrání novému pokusu. Chyba čtení či zápisu cache nezablokuje dostupný výsledek serveru. Chybějící autor a popis se převádějí na prázdný text, neznámá délka na nulu a chybějící název na ID videa. Rádio může výsledky promíchat, aniž by změnilo pořadí uloženého hledání. Globální cache si při zápisu ponechá nejvýše tři platné dotazy; obrázky se v ní dál uchovávají jako původní URL.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:2d69c571f934bc77320c64738a05f6c61a7db9336a94cba8573c7abf3eddf5c1 -->

Služba běžného hledání uchovává jen poslední dotaz potřebný při návratu do formuláře. Další stránky nehromadí starší kopie v paměti. Po spotřebování posledního dotazu lze zadat nový; uložená historie hledání zůstává samostatná a zachovává své pořadí.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:31374ba7330c1b350ebc6b21de004695c471ae50b9791a551bf930a0f18aa82f -->

Běžné hledání zachová tlačítko Další také na stránce složené pouze ze skrytých mixů nebo nepodporovaných typů výsledků. O konci rozhoduje prázdná odpověď serveru, nikoli počet položek po místním filtrování. Výpadek, neplatná odpověď nebo nepoužitelná metadata vrátí chybu seznamu a neposunou uloženou stránku navigace; platná prázdná stránka se dál zobrazí s možností návratu. Další stránka se nestahuje předem.

### Krátkodobá cache běžného hledání

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:653d354d04fe3c2a75b59c76b1cca9802acecd077778abd840cd374a73203e65 -->

V **Nastavení → CACHE** je **Cache hledání (minuty; 0 = vypnuto)**. Výchozí doba je 5 minut, nejvýše 60; platí také hlavní přepínač cache. Samostatně se ukládají stránky běžného hledání a hledání v konkrétním kanálu. AF3 multisearch se dál řídí obecnou dobou cache.

<!-- /coderabbit-ai-generated:v1 -->

V kontextové nabídce uloženého dotazu v historii je **Obnovit výsledky hledání**. Zahodí uložené stránky a velikosti stránky jen pro vybraný dotaz a jeho filtry, jazyk, region a API cestu na aktuálním serveru/účtu. Následující navigace může znovu použít čerstvá data; příznak obnovení se nepřenáší na každou další stránku. Volba **Vymazat cache** odstraní i tyto výsledky aktuálního profilu.

SQLite uchovává původní ověřené odpovědi, včetně platných prázdných stránek. Mixy se filtrují a kvalita náhledů se vybírá při každém načtení seznamu, takže jejich změna nevyžaduje nové hledání. Náhledy získají aktuální místní adresy i po restartu služby. Chyby serveru se neukládají; porucha cache nezablokuje funkční hledání. Zkrácená doba platnosti se ověřuje také u starších záznamů. Změna serveru nebo účtu během načítání zruší jeho výsledek a data se nemohou uložit pod novým profilem.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:0614009b078dfc98a4a8c0aa7c3c5e498d54c29cf8353f9eb21433497baa11a4 -->

V syntetickém testu deset stejných načtení běžného hledání provedlo jediný požadavek na poskytovatele místo deseti. Ověřeno i po znovuotevření databáze. Nejde o měření doby vykreslení Kodi ani rychlosti produkčního serveru.

### Hledání v konkrétním kanálu

Na položce kanálu, včetně seznamu odběrů, otevřete kontextovou nabídku **Hledat v tomto kanálu**. Zadejte výraz; výsledky se zobrazí v samostatném seznamu s názvem kanálu a dotazem. Zrušení dialogu ponechá aktuální seznam. Běžné hledání a jeho historie se nemění.

Funkce používá API `/api/v1/channels/<id>/search`. Podporu potvrzuje [zdroj TubeHaus](https://github.com/biolend83/tubehaus/blob/57e3a184b1689d5f2366f4bb7b0b6a6bde3333d4/server/tubehaus_server.py); dostupnost na konkrétní nasazené instanci je nutné ověřit. Při nedostupném či neplatném výsledku doplněk oznámí chybu. Výsledky se automaticky nenahradí globálním hledáním ani lokálním yt-dlp.

Přebírají se celé stránky serveru; nastavení počtu výsledků běžného hledání je nezkracuje. Navigace končí nejpozději na stránce 20 podle limitu serveru. Skryté mixy či nepodporované typy výsledků nezablokují přechod na další stránku; prázdná odpověď serveru jej ukončí. Další stránky se nestahují předem.

Krátkodobá cache rozlišuje kanál, dotaz, stránku, server/účet, API cestu, jazyk a region. Respektuje **Cache hledání** i hlavní přepínač cache. Pro okamžité nové výsledky použijte **Vymazat cache**. Náhledy a filtrování se vyhodnotí při načtení podle současných voleb. Změna profilu během dialogu nebo načítání výsledek zruší.

Syntetické ověření: 20 stejných načtení použilo jediný požadavek; všech 35 položek stránky zůstalo dostupných. Ověřen byl i skutečný místní HTTP přenos, ukládání do SQLite a předání smíšených výsledků do rozhraní Kodi s jeho testovací náhradou. Nejde o ověření živého serveru nebo vzhledu v Kodi/AF3.

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:353947a7228ede43be534bb5bd37e871bebbc1b511b0c844f287a28c63f81426 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:b30942162e01f2de8ee43128b6a712e4ff553c13c0553b5ec5a8fbe503617f87 -->

## Příprava nalezené stránky v cache

Při zásahu globální cache vyhledávání se ověřuje a kopíruje nejprve požadovaná stránka. Platný výsledek tak nepotřebuje znovu vytvářet videa a náhledy z ostatních uložených stránek. Výsledek zůstává samostatnou kopií pro volajícího; platný zásah neprovádí požadavek na server ani zápis cache. Neplatný či vypršený výsledek dál používá běžnou cestu obnovy.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:a73bf7fd1218c357c495fa0c9324e21ca6d823f3c7f435e65bc39c7e85ba2ca7 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:380dfd1a244a714a8be96d24d86f933dc29557582df61f74774f7521ca472e69 -->

Syntetické párové měření v Pythonu 3.14.4: tři uložené stránky po 200 videích, šest náhledů na video, sedm párových běhů po dvaceti zásazích. Počet připravovaných videí při jednom zásahu klesl z 600 na 200; v obou verzích se jednou načetl a dekódoval stejný JSON. Medián času funkce byl 12,4184 ms před úpravou a 6,8183 ms po ní; samostatně měřená špička alokací Pythonu klesla z 2 598 293 na 1 996 533 bajtů. Vrácená data byla shodná.

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

Jde o měření funkce nad syntetickými daty bez Kodi, vykreslování, IPC a serveru. Výsledky jsou v `downloads/tube-er-search-cache-benchmark.json`; reprodukce: `python3 tools/benchmark_search_hits.py --output /tmp/tube-er-search-cache-benchmark.json`. Report obsahuje revizi původního kódu a SHA256 měřených souborů.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:97e72c5b41ed3048a81784625825e0ae7a3540cd5c68b5732fcf92b93fe759fc -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:8bbe6bff1cc5b8fe76fe295e6dc32090b7ebeda2a99a28b98e01e5d0c3e9be99 -->

## Rozsah uložených voleb AF3

Počet výsledků AF3 se při použití omezuje na 5–20 podle mezí nastavení; výchozí hodnota zůstává 10. Starší uložená nula tak nevytvoří prázdnou stránku s opakujícím se odkazem **Další**. Hodnoty uvnitř rozsahu se zachovají, včetně staršího nestandardního kroku. Neplatný text či nečíselná hodnota použije dosavadní výchozí hodnotu.

Prodleva nepřesáhne 5000 ms, výchozí hodnota zůstává 600 ms. Starší nulová nebo záporná hodnota zachovává hledání bez čekání; menší kladné ručně uložené hodnoty se dál použijí ve stávajících krocích po 50 ms. Nečíselná stránka z odkazu se dál odmítne; číselná stránka 0 nebo záporná se normalizuje na první stránku. Běžné kladné stránky a volby v nastavení se nemění.

## Opožděné výsledky AF3 hledání

<!-- /coderabbit-ai-generated:v1 -->

Před načtením výsledků, po získání dat, po přípravě náhledů a před předáním položek ke zobrazení se ověřuje aktuální dotaz a zachycený profil. Novější dotaz, změna serveru/účtu či přístupové konfigurace a ukončování Kodi zruší předání starého seznamu. Již odeslaný požadavek může doběhnout; jeho výsledek se po změně profilu nepoužije. Čekání před hledáním používá jeden objekt Monitor pro celý požadavek.

Sdílené hledání ověřuje zachycený profil také při čtení cache, po odpovědi serveru a před dalším zápisem. Odpověď, během níž se profil změnil, se nepředá jako platný výsledek ani nezapíše do sdílené cache nově vybraného účtu. Změna hesla či SID sama nezakládá novou místní Knihovnu. Stránkování dál spotřebuje všechny dostupné položky uložené stránky před přechodem na další serverovou stránku; nepřidává se dopředný síťový dotaz.

## Náhledy vyhledávání po restartu služby

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

AF3 vyhledávání uchovává původní adresy obrázků v cache. Při zobrazení stránky služba převede jen vybrané náhledy na aktuální místní adresy, dávkově po nejvýše 200. Po restartu služby tak platná cache nepotřebuje nové vyhledávání. <!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:1c692174e230e2617cb03ded5bc1b3420b9038c1f6ceb9f02b776fe8beefe401 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:4bf9d4ed7617fb5cb67921b928e2eb72e5bc78ee82916bdf4a6cd4e7b38ecf64 -->

Pokud služba není dostupná nebo vrátí neúplnou či neplatnou dávku náhledů, položky použijí místní grafiku. Knihovna i vyhledávání zachovají všechna videa a pořadí; přehrání uloženého playlistu sestaví úplnou frontu i při takové chybě obrázků.

Stejné pravidlo platí pro skladby serverové hudby: alba, interprety, mixy i výsledky hledání. Dávka má nejvýše 200 URL. Chybějící odpověď, nesprávný počet nebo neplatný typ obrázků nahradí grafiku pouze v postižené dávce; další skladby zůstanou se správnými náhledy. Doplněk kvůli obrázkům neopakuje požadavek ani nestahuje náhradní obrázky přímo. Režim „Místní grafika“ předávání URL službě zcela vynechá (v místním scénáři 401 skladeb: 3 volání → 0). Jde o počet místních volání, nikoli měření doby načítání Kodi.

Hudební seznam i rádio používají konfiguraci zachycenou při otevření. Přepnutí serveru, účtu, API cesty nebo přihlašovacích údajů během dialogu, načítání nebo přípravy seznamu akci zruší. Opožděná odpověď nezobrazí stránku původního účtu a příprava přehrání ponechá dosavadní frontu. Místní služba před zahájením čekajícího požadavku ověří stejný profil. Již odeslaný požadavek tím nelze vzít zpět. Nabídky rádia a textů skladeb zůstávají dostupné.

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 --> Totéž předání používá i generovaný playlist rádia. Starší nekompatibilní cache vyhledávání se jednorázově obnoví.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:28b08fbd6d3cc9c3d3dc9a63f71cf9db5cedaa8266394bf9011f131a205bcf83 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:ae0f5bc126649cfe2bd1b769d5dbc80769c62b518bc51b99e7b20fc13c836bec -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:a2adacbc4e3f2baedefff997bc677a55cd6d838b3c1242799d75fd891cb4881b -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:9aa0c194377045749154aa10bbf4445cbab15c38ef51d1407ecb2bd7f3a37b9d -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:b1400fcd8f77d1ca3cb6f853849423e2341967a33c88d036ea93e52b5fe18877 -->

## Kontrola větších seznamů historie

Při dohledávání chybějících metadat místní historie se ID ověřují v dávkách nejvýše 200. Větší seznam tak nepřekročí limit parametrů SQLite a neoznačí už uložená videa za chybějící. Pořadí, opakovaná ID i oddělení účtů zůstávají zachované. Kontrola nic nezapisuje. Pokud databáze skutečně selže, platí dosavadní konzervativní náhradní chování.

Ověřeno se sníženým limitem SQLite 300 parametrů: z 1003 vstupních ID bylo správně vráceno 402 chybějících místo původních všech 1003. Jde o výsledek místní kontroly, nikoli počet skutečně odeslaných HTTP požadavků. Nativní serverová historie TUBEHAUS tuto místní kontrolu nepoužívá.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:8ddefe5d5060f491750d6b789a68e124d40c8f5fa607def6845622651dce9411 -->

## Opakované čtení původní historie

Před čtením místní historie se už při nezměněné databázi neopakuje průchod celou původní tabulkou. Služba si pamatuje výsledek převodu jen po dobu stejného připojení a pro daný profil. Vlastní zápis nebo commit jiného připojení kontrolu zneplatní; později doplněné původní záznamy se tak dál převezmou. Po opětovném otevření databáze proběhne kontrola znovu. Výsledek se pamatuje až po úspěšném commitu, ne po chybě či vrácení transakce.

Na 10 000 syntetických původních záznamech klesl počet instrukcí SQLite pro další stránku 20 položek s offsetem 200 z 210 999 na 962; při ověření dvou ID z 210 088 na 51. Obsah a pořadí byly shodné. Jde o práci místní SQLite, nikoli měření rychlosti Kodi nebo serveru. Vlastník převodu, oddělení účtů a přednost novějších metadat zůstávají zachované. Schéma databáze se nemění. Úprava se týká kompatibilní místní historie Invidious; nativní historie TUBEHAUS dál používá serverovou cestu.

## Index místní historie

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

Místní SQLite historie má index podle profilu, času a ID videa. Čtení stránky tak nepotřebuje dočasné řazení celé historie; index využije i hledání nejstaršího záznamu při doplňování starších stránek. Index se vytvoří při příštím otevření databáze a další otevření jej znovu nevytváří. Záznamy, pořadí včetně shodných časů a oddělení účtů zůstávají zachované.

Tato úprava urychluje práci s místní historií používanou kompatibilním backendem Invidious. Historie TUBEHAUS dál načítá aktuální stránku ze serveru; její požadavky ani pravidla cache se nemění. Ověření na SQLite zahrnuje převod existující databáze, opakované otevření a kontrolu integrity.

## Procházení historie sledování

<!-- /coderabbit-ai-generated:v1 -->

Historie TUBEHAUS načítá při každém otevření aktuální serverovou stránku; neukládá se do cache metadat ani do diskové cache adresáře Kodi. Každé běžné otevření provede jeden požadavek na historii a nedohledává detaily jednotlivých videí. Počet položek respektuje nastavení velikosti stránky.

Odpověď se kontroluje ještě před přípravou položek. Změna serveru, účtu nebo jeho přístupového nastavení během požadavku či převodu zahodí rozpracovaný výsledek. Chybná odpověď se předá jako neúspěšné načtení; platná prázdná historie zůstává úspěšná. Chybějící datum a neplatná volitelná délka zachovávají dosavadní zobrazení bez data a s nulovou délkou.

Od druhé stránky je dostupné **Předchozí**; navigace funguje také při přímém otevření pozdější stránky a používá ji i historie Invidious. Nezapisuje kvůli tomu další navigační soubor. Průběžné odesílání pozice přehrávání má nadále vlastní nastavení a interval.

## Synchronizace historie

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:9dbc1a76af0e5b79055b8fec520d2df25e8ab542dccbf6ba3fa5cc19aa5911d9 -->

Globální přepínač **Synchronizace historie sledování** lze měnit pro oba servery i před přihlášením. V režimu TUBEHAUS ovládá průběžné odesílání pozice videa tohoto addonu každých 15 sekund. Vypnutí se projeví při dalším cyklu; nepřepisuje už uloženou historii. Při změně účtu se pozice dříve spuštěného videa nepřenáší do nového profilu.

Před odesláním se znovu ověří běžící video, jeho ID, profil i přepínač synchronizace. Pokud se během čtení pozice nebo délky přepne video, neúplný snímek se přeskočí a další cyklus načte aktuální přehrávání. Pozice nového videa se tak nezapíše pod ID předchozího. <!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:584672d89e4db2c2d27e71c78c149c1b8d052110262c7f7fddf9d9aaf25e81af -->

Při pravidelné kontrole po 15 sekundách se stejná potvrzená pozice a délka v rámci jednoho přehrávání znovu neodesílá. Změna pozice, nové přehrávání či neúspěšný zápis se zpracují při další kontrole.

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

## Přihlašování k serveru

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:fb45f623c5af7b3cb3a2aac72f3d0354fa3c95793346e99da8efbb39ffecab3c -->

Souběžné požadavky se stejnou vypršenou relací sdílejí jedno obnovené přihlášení. Opožděná chyba HTTP 401 nesmaže už obnovené cookies. Po přihlášení se opakuje nejvýše jednou pouze čtení GET; zápisy playlistů, historie nebo odběrů se automaticky neopakují. Chyby 403 tímto nejsou považovány za vypršené přihlášení.

Přihlášení ověřuje původní profil také po odpovědi. Při změně účtu, serveru či přihlašovacích údajů během požadavku nehlásí úspěch původního přihlášení ani nepřebírá jeho SID do nově zvoleného profilu. Nativní klient zahodí cookies z opožděného nebo odmítnutého přihlášení. Původní režim se SID přijímá pouze cookie nově vydanou úspěšnou odpovědí přihlášení; stará cookie v relaci nezmění chybu serveru na úspěch. Přesměrování HTTP 302 s novým SID zůstává podporované bez následování cílové adresy.

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:ea368a1933a0b0621ca448cf82224561ca76565f5db831da1db7d35240370b3c -->

## Převzetí starších místních dat

Původní historie a Knihovna zůstávají zachované. Jejich kopii převezme pouze první profil Invidious; TUBEHAUS je nepřebírá. Souběžné spuštění dalších profilů nepřepíše vlastníka převodu ani jejich vlastní uložená data. Historie se zveřejní až po úplném zápisu JSON; Knihovna až po dokončení SQLite zálohy včetně WAL. Při chybě zápisu nevznikne neúplný cílový soubor, který by blokoval další pokus. Existující soubory daného profilu mají přednost. Převod neslučuje různé účty.

## Cache serverových metadat

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:52e578d23ad46f74e3fb3f4e71bbfaeeead472f3654e9eb268a99f223dcd8191 -->

**Cache metadat serveru** má výchozí životnost 5 minut, rozsah 0–60; 0 ji vypne. Respektuje také hlavní **Povolit cache**. Zahrnuje nativní knihovnu/odběry, obsah serverových playlistů, feed, témata, hudební hledání/alba/interprety a vyžádané texty skladeb. Stejná odpověď playlistu se sdílí mezi stránkami, stejně jako odpověď knihovny mezi playlisty a odběry. Ukládají se i platné prázdné výsledky; chybové a neplatné odpovědi se neukládají.

U hudby, témat a textů skladeb se ověřuje také vnitřní tvar položek: seznamy skladeb a karet, jejich ID, oddíly s položkami a dvojice s textem řádku. Vadná odpověď se neuloží a poškozený starší záznam se při čtení přeskočí. Další otevření tak může načíst opravenou odpověď serveru bez ručního mazání cache. Prázdné seznamy, chybějící volitelné údaje i neznámá doplňková pole zůstávají podporované. Samotná čerstvá odpověď API se nepřepisuje a nevzniká automatická smyčka opakovaných požadavků.

V místním ověření se skutečnou SQLite první vadná odpověď způsobila chybu stránky; další otevření už zobrazilo zdravá data a třetí použilo cache. Celkem šlo o 2 požadavky. Dříve se vadná odpověď vracela ze stejné cache i při druhém a třetím otevření. Ověřeno pro hudební hledání i stránku tématu; jde o chování v řízeném testu, nikoli měření Kodi.

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:05aabbc52786bb599fb53b28f2c082f87d4800bd2626de67d64e55e852eab48e -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:55502f909b7c07f38d59f8167e88cf930c4373d62587c05201c40ec09726592e -->

Klíče zahrnují účet/server, endpoint a parametry včetně dotazu/jazyka/regionu. Cache přežije restart služby. <!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:e476d4dd598e3c61344a5edecdb4875b838eecf3bbb4c9cb8745d38f3a0f4990 -->

Nativní API si drží cache konkrétního profilu spojení. Opožděná odpověď ani mazání ze staré instance tohoto API nezasáhne cache nového účtu či serveru. Změna profilu během čtení cache zruší tento výsledek; již běžící síťové čtení může dokončit odpověď původnímu volajícímu, ale neuloží ji do nového profilu.

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 --> <!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:280d5cf2369558f0fed786a1fe17c4e2d6c92097922e3e687c2c81567b82f319 -->

Změna knihovny z addonu vyprázdní nativní serverovou cache a dočasné modely služby; změny provedené ve webu se objeví po vypršení. U playlistu lze použít Aktualizovat, pro všechny sekce Vymazat cache. Nižší nově nastavená životnost se uplatní i na již uložené záznamy. Souběžně zahájené starší čtení už po změně nebo vymazání cache znovu neuloží zastaralou odpověď. Právě běžící čtení ještě může jednou vrátit původní data; další načtení je získá ze serveru.

V režimu TUBEHAUS zůstávají po úpravě knihovny uložené veřejné výsledky hledání, hledání v kanálu, stránky kanálů a veřejných YouTube playlistů. Mají dál původní dobu platnosti; úprava knihovny ji neprodlužuje. Soukromé serverové playlisty, Likes / Watch later / Dislikes, odběry i ostatní nativní metadata se při změně dál obnovují. Ruční **Vymazat cache** vymaže také veřejné stránky. Původní režim se SID ponechává úplné mazání cache po změně knihovny.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:daedc274edf06bcde6bb1fbe0206f64fbe7336c3b14ea3c61d84df3e3a5f5185 -->

Syntetický test nad skutečnou SQLite: 20 úprav knihovny s opakovaným otevřením veřejného hledání, hledání v kanálu, stránky kanálu a veřejného playlistu potřebovalo včetně prvního otevření celkem 5 požadavků na katalog místo původních 105 (čtyři stránky a detail kanálu). Zápisů na server bylo v obou případech 20. Jde o počet požadavků v řízeném testu, nikoli měření rychlosti zobrazení Kodi nebo obrázků.

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

Přehrávací URL, video extrakce, titulky, historie, pozice, seznam cast zařízení/polling a náhodné mixy se touto cache neukládají. Dřívější opravy volby zdroje titulků jsou zachované. Nasazení serveru je server + Caddy + bgutils; kompatibilní názvy cest `/api/v1` či `/companion/videoplayback` neznamenají požadavek na samostatnou službu.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:b700023df78e1ea7a11133ceb01bff6c158410ea8d19aec07992749fc9d83150 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:e68b09b132f9adfb89e69846f125f1c186f3320c927e148586083d3aa30392fc -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:d9c197a40c6420470e9c36eeb12a1bac847e28c9c9e600f6c1ee3ebad87a4dcb -->

## Nabídky hudebních seznamů

Společné popisky akcí rádia a textů skladeb se přeloží jednou při přípravě neprázdného hudebního seznamu. Každá skladba dál dostává samostatnou nabídku se svým ID, názvem, interpretem a délkou. Další otevření i samostatné vytvoření položek načtou aktuální jazyk znovu. Prázdná příprava ani zrušení při načítání obrázků tyto překlady nepotřebují. Nevzniká globální ani souborová cache popisků.

Porovnání skutečné cesty hudebního hledání s 200 syntetickými skladbami snížilo počet volání překladů těchto dvou akcí ze 400 na 2. Kompletní položky včetně popisků, vlastností, metadat, grafiky a příkazů byly shodné; každá z 200 nabídek zůstala samostatná. Zachováno bylo jedno volání služby pro metadata, jedno pro obrázky a osm čtení aktivní konfigurace. Jde o počty práce v Pythonu s nahrazeným rozhraním Kodi a služby, nikoli o čas načtení skutečného widgetu nebo serveru.

## Chybějící hudební údaje

<!-- /coderabbit-ai-generated:v1 -->

Server může u skladeb i karet vrátit chybějící nebo `null` název, interpreta či typ karty. Výběr rádia pro takovou skladbu použije její ID a dál zachová vazbu mezi zvoleným řádkem a videem. Chybějící název alba či interpreta dostane čitelný popisek podle ID. Pokud karta ve výsledcích neuvádí typ, sekce interpretů ji otevře jako interpreta a sekce alb jako album. Výslovně uvedený typ, platné názvy, pořadí a stávající vzhled se zachovají.

Do parametrů pro texty skladeb a do připravované fronty se chybějící interpret a jeho ID předají jako prázdný text, chybějící délka jako nula. Nevznikají parametry s doslovným textem `None`. Úprava probíhá až při přípravě položek; původní odpověď serveru a uložená cache zůstávají beze změny. Opakovaný výběr může dál využít vyhledávání z cache a načte jen nový živý mix. Kontrola změny profilu po výběrovém dialogu zůstává zachovaná.

## Hudební seznamy při výpadku serveru

<!-- /coderabbit-ai-generated:v1 -->

Hudební hledání, album, interpret a mix rozlišují neúspěšné načtení od platného výsledku bez skladeb. Nedostupná odpověď služby už nezveřejní úspěšný prázdný adresář a při spuštění rádia se nehlásí jako nenalezené skladby. Chybu služby hlásí její dosavadní diagnostika; hudební seznam nepřidává druhé stejné upozornění. Chybná odpověď HTTP 200 s chybovým obsahem či bez potřebného seznamu se odmítne. Po dalším otevření se může načíst zdravá odpověď a dále využít stávající cache.

Platný prázdný seznam zůstává úspěšný, interpret podporuje skladby i samostatné sekce alb a hlavní hudební nabídka při nedostupných tématech zachová hledání a rádio. Neúspěšná příprava rádia nemění přehrávací frontu. Změna profilu během požadavku zahodí výsledek bez hlášení novému účtu. Chyba samotných obrázků dál ponechává dostupné skladby. Hudební adresáře nepoužívají diskovou cache adresářů Kodi; síťové požadavky, pravidla cache serverových metadat a obecné API odpovědi se touto opravou nemění.

## Nová serverová funkce: texty skladeb

<!-- /coderabbit-ai-generated:v1 -->

V seznamu skladeb z hudebního hledání, alba, interpreta nebo mixu otevři kontextové menu **Zobrazit text skladby (server)**. Text se vyžádá teprve po této akci. Používá `/api/p/yt/music/lyrics` s parametry `v`, `title`, `artist`, `len`. Zobrazí čitelný text v dialogu; časované karaoke se nepřidává. Když není shoda, dialog to oznámí. Funkce vyžaduje podporu endpointu v nasazeném serveru.

Kontrakt byl porovnán s [primárním zdrojem TubeHaus](https://github.com/biolend83/tubehaus/blob/57e3a184b1689d5f2366f4bb7b0b6a6bde3333d4/server/tubehaus_server.py). Nejde o potvrzení verze nasazené na tvém serveru.

## Samostatný modul VIEWTYPES pro jiný addon

Soubor `lib/invidious/viewtypes.py` obsahuje celou funkci `apply_view_mode`. Samostatná kopie ke stažení se jmenuje `af3_viewtypes.py`. Zkopíruj ji do `lib/` jiného addonu a zavolej po dokončení adresáře:

```python
from af3_viewtypes import apply_view_mode

# Všechny ListItems a setContent musí být připravené před tímto místem.
xbmcplugin.setContent(handle, 'videos')
xbmcplugin.endOfDirectory(handle)
apply_view_mode(
    501,
    plugin_url='plugin://plugin.video.jiny_addon/',
    video_list=True,
    widgets=False,
    multisearch=False,
)
```

V [AF3 Includes_Views.xml, revize b87fd31](https://github.com/jurialmunkey/skin.arctic.fuse.3/blob/b87fd31af08e59a3d0ff4a881be4cfa9c5686c61/1080i/Includes_Views.xml#L228) je 501 Landscape Row a 511 Landscape Wall. ID závisí na verzi a aktivním skinu; použij pohled, který je v tvé instalaci dostupný. Hodnota 0 zachová volbu skinu. Výběr `videos`/`episodes`/`movies` se stále řídí obsahem; dostupnost některých pohledů určuje skin.

Funkce posílá `Container.SetViewMode(ID)` bez pevného čekání 200 ms. Kontroluje aktivní okno Videos i cestu doplňku, odmítá nečíselné ID a přeskočí widgety, multisearch a seznamy složek. <!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:a16c2829918cb8e5db3803a4f8b50ecb59f24e1cee1ef69306c9450e0285ea66 -->

V TUBE.ER se počet videí počítá z opravdu odevzdaných ListItems. Po úspěšném dokončení adresáře se režim použije pouze pro odpovídající cestu včetně parametrů; pokud Kodi ještě zobrazuje předchozí adresář, krátce se ověří, zda už přešlo do cílového.

<!-- /coderabbit-ai-generated:v1 --> Obsahový typ se čte jednou na adresář.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:0a50ecf25f86a8b86c53cffcd59ecacc14c9aa55309b7d88b4b975f2d813cba7 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:338be5a1ed5359aa9fa82aebd1d498a5ec3536a58bd1b8cc326698e73a72c83c -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:e64a7e8d890bded20c937a033268eea7ed85f0952894d26bd2db76e814cb9a46 -->

## Ukládání historie a seznamů

JSON soubory historie hledání, navigace a uložených rádiových playlistů se zapisují nejprve do dočasného souboru ve stejné složce. Po dokončení se původní soubor atomicky nahradí. Selhání serializace nebo nahrazení zachová předchozí soubor; souběžné čtení uvidí dokončenou starou nebo novou verzi. Zápis stále ukládá celý snapshot; neslučuje souběžné změny více procesů a nezaručuje uchování poslední změny při výpadku napájení.

Další stránky stejného posledního hledání už zbytečně nepřepisují soubor historie. Návrat ke staršímu dotazu změní pořadí a uloží ho jednou. Obsah, oddělení účtů a ruční správa historie zůstávají zachované.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:72bf6b2001b12cb16564785027bcfacf3309a7863e2f272802e6c35bb81d2b99 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:7cb886905ab3cb4e12447a445c266b055d5ee981bcd0da8ab40c6d1c3383c242 -->

## Kontrola serverové knihovny a soukromých playlistů

Před opětovným použitím a uložením serverové knihovny se kontrolují také jednotlivé záznamy playlistů, odběrů a seznamů Likes / Watch later / Dislikes. Soukromé playlisty ověřují položky ještě před převodem či dohledáváním názvů. Neplatná odpověď se neukládá; poškozená starší cache se zkusí znovu načíst ze serveru. Chyba se předá běžnou cestou jako nedostupný seznam a nevyvolá veřejné náhradní načítání soukromého playlistu.

Chybějící volitelné části knihovny dál znamenají prázdné seznamy. Je-li jedna část neplatná, ostatní použitelné části se mohou zobrazit, ale celá poškozená odpověď se neukládá do cache. V soukromých playlistech zůstávají podporovaná ID bez metadat i prázdná místa po nedostupných videích. Jejich pozice a počet se zachovávají pro stránkování a odebírání. <!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:ce3fb1b77475b7ca12843ad4d466233e1e83bf8eec0f50cb2154bc12eb035821 -->

Chybná položka mimo požadovanou stránku neblokuje ostatní platné stránky; celý neplatný snapshot se přesto neukládá. Převádějí se pouze položky požadované stránky. Celé fronty dál nevyžadují dohledávání názvů jednotlivých videí; to je vyhrazené zobrazené stránce.

<!-- /coderabbit-ai-generated:v1 -->

## Feed: dokončení serverové obnovy a chyby

<!-- /coderabbit-ai-generated:v1 -->

Serverový feed označený `updating=true` se sdílí v cache nejvýše 5 sekund, případně kratší dobu podle nastaveného TTL serverových metadat. Další otevření pak může získat dokončenou obnovu. Hotový feed dál používá běžné TTL; vypnutá cache zůstává vypnutá. Pravidlo platí i pro starší uložené rozpracované odpovědi po restartu služby. Doplněk kvůli tomu nespouští nové pravidelné dotazování.

Neplatná struktura feedu ani chybné položky se neukládají. Poškozený záznam cache se zkusí načíst znovu ze serveru. Výpadek se předá jako neúspěšné načtení bez výjimky při tvorbě položek a bez zápisu navigační historie; platný prázdný feed zůstává úspěšný. Složka kanálů je na první stránce dál nad videi a přidá se až po úspěšném získání feedu. Odpověď, během níž se změní aktivní účet/server, se nezobrazí.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:e73c1369e2f0e1a8bb0f97602a0e792f8a9b71788a7e2d9535aca2fdfde548c0 -->

## Platnost obecné cache

Obecná životnost cache respektuje nastavení 1–168 hodin, výchozí hodnota je 24 hodin. Neplatná uložená hodnota, například text nebo `NaN`, použije výchozí hodnotu a nezablokuje spuštění doplňku. Číselné hodnoty mimo rozsah se omezí na meze nastavení; starší zápis jako `24.0` zůstává podporovaný.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:edac41c86e248f28bdb6361e53dd804f9b246d83c01068a2ffa3528e40cf4560 -->

Totéž čtení hodnoty používá obecná disková i paměťová cache. Zápis s vlastní životností používá přímo tuto životnost a znovu kvůli ní nečte obecné nastavení. Například krátké TTL serverových metadat tak zůstává zachované. Vypnutá cache dál neukládá data.

Vyhledávání předává aktuální životnost i paměťové cache. Zkrácení nastavení proto při dalším hledání odmítne starší výsledek také v již běžící instanci. Nové zápisy používají právě nastavenou dobu; prodloužení životnosti neobnoví záznam, kterému už skončila původní platnost. Kontrola nepřidává další čtení nastavení ani požadavek na server při platném zásahu do cache.

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:41ff3baa0946a2e18dfbf88ad5bfdf55647d7c40006d360f1b07a58679b5241e -->

## Cache dohledaných názvů playlistů

Hlavní **Povolit cache** řídí také opětovné použití názvů a dalších drobných metadat dohledaných pro položky soukromých playlistů, které server původně vrátil jen jako ID. Při vypnutí se tato pomocná paměť nepoužije ani neplní; po opětovném zapnutí začne čerstvá. Změnu nastavení zpracuje služba běžným způsobem.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:19701d16571f9f47a0865e661ca37799cd1e579ca8609628bcb9b506de1df5f5 -->

Při otevření stránky se použijí všechny platné uložené názvy. Nová dohledání jsou omezena na čtyři na stránku; nedohledané položky zůstávají viditelné pod ID. Ruční **Vymazat cache** a výslovná obnova nativního playlistu odstraní také dohledané názvy.

<!-- /coderabbit-ai-generated:v1 --> Probíhající starší dohledání pak nepřepíše stav po vymazání, překonfigurování nebo zavření klienta. Běžná úprava Likes či playlistu dál zachová platné dohledané názvy, aby nevyvolávala další požadavky na detaily videí.

Dosavadní pomocná cache má nejvýše 512 záznamů, úspěšný název platí 30 minut a neúspěšné dohledání 60 sekund. Toto pomocné TTL je oddělené od TTL serverových seznamů. Dohledává se pouze právě zobrazená stránka, stejná ID se sloučí a běží nejvýše dva požadavky současně. Načtení úplné fronty či castu samo názvy jednotlivých videí nedohledává.

## Paměťová cache služby

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

Hlavní **Povolit cache** řídí také dočasné detaily videí/kanálů/playlistů a opětovné použití metadat při zápisu pozice přehrávání. Změna přepínače se projeví po zpracování změny nastavení službou; restart Kodi není potřeba. Samotné odesílání pozice zůstává aktivní i bez cache.

Každá skupina drží nejvýše 256 nedávno použitých položek. Čtení posune položku mezi nejnovější; po zaplnění vypadne nejdéle nepoužitá. U detailů zůstávají původní doby platnosti (video/playlist 30 minut, kanál nejvýše 60 minut). Při procházení více než 256 různých položek se tedy starší detail může načíst ze serveru znovu ještě před vypršením. Místní uložené playlisty ani jejich počty videí se tím neomezují.

## Postupný úklid cache

<!-- /coderabbit-ai-generated:v1 -->

Při zápisu cache se odstraní nejvýše 200 vypršených záznamů. Index expirace umožňuje vyhledat kandidáty bez procházení živých dat. Stará databáze dostane index při otevření; aktuální metadata i historie zůstávají zachované. Uvolněné stránky SQLite znovu využije, velikost souboru se po úklidu nemusí okamžitě zmenšit. Na cestě čtení widgetů žádný úklid ani VACUUM neběží.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:1a9afbbdf756d5668660bcd0a8d92090c7a936f23814de0e38a8cf74634e769b -->

Mazání podle prefixu nově bere `_`, `%` a zpětné lomítko doslova, aby nezasáhlo jiné skupiny cache. Nulové nebo záporné TTL nevytváří nepoužitelný záznam a odstraní starou hodnotu stejného klíče.

Cache a historie synchronizují celé transakce i čtení sdíleného SQLite spojení mezi vlákny služby. Neúspěšný zápis historie se vrátí celý zpět; souběžný zápis cache nemůže omylem potvrdit jeho rozpracovaná data. Síťové požadavky tento databázový zámek nedrží. <!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:ce55027ff8fcc6c6c5fc62cf07fba2ecd5f1aa267afbf4ab47aef7079c5fe7a4 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:e96a30fddef0846b191dff9a2b92914d613c92e064d4dc04ef9282d21166dcd6 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:b9307fd8d07ae19d7975c2bfd8348b8a9f539b246268c3c08817a52632de4783 -->

Generované playlisty rádia připravují každou přehrávanou položku jen jednou, v původním pořadí. Soubor cache rádia se načte až při ukládání úspěšně vytvořeného rádia, pokud je jeho cache povolená. Běžné procházení tento soubor neotevírá. Vypnutá cache neprovádí zápis; chyba jejího čtení nebo zápisu se zapíše do logu a nezmění výsledek již spuštěného přehrávání.

Příprava obrázků dlouhé fronty kontroluje zrušení také mezi dávkami nejvýše 200 URL. Po zrušení dialogu nebo změně původní konfigurace neodešle další dávku; neúplnou přípravu zahodí před vytvářením položek a úpravou dosavadní fronty. Již odeslaný požadavek může doběhnout. Opožděná chyba po zrušení nevytváří varování o obrázcích. Při dokončení zůstává zachované pořadí i metadata všech položek.

<!-- /coderabbit-ai-generated:v1 -->

Při přípravě generované fronty se překlad náhradního názvu načte pouze tehdy, když některý název chybí nebo má hodnotu `None`, a v rámci jedné fronty nejvýše jednou. Kodi pak dostane textový název; další fronta si překlad načte znovu. Ukládání rádia tento překlad také vyhodnotí až pro chybějící klíč názvu, nejvýše jednou na uložení. Existující prázdné a `null` hodnoty v JSON cache se zachovávají.

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:a584620dfc4aad1223cf8d267e2f98922590e485a35ba956e91e9da3458612f9 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:afed0647dc2527a74ee02a384d87f76518f9828e7b55e73368f64437719b6051 -->

## Stránkování veřejných playlistů TUBEHAUS

Veřejné YouTube playlisty nyní používají serverový parametr `page`. Doplněk z jeho odpovědi vybere požadované položky, takže nastavený počet videí na stránku platí také pro TUBEHAUS. Stránka přesahující hranici 100 položek načte potřebné sousední serverové stránky. Celé fronty a výslovná obnova Knihovny používají stejný převod a zachovávají původní pořadí a pozice.

Opakované otevření stejného okna používá stávající cache playlistů podle účtu, API a jazyka. Aktualizovat odstraní všechna okna vybraného playlistu v daném jazyce. Starší chybné záznamy veřejných playlistů TUBEHAUS se nepoužijí. Výslovná obnova Knihovny nadále čte přímo server; následné widgety používají uloženou SQLite.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:073473a8d1ba622cfaaf8754e66821cd6fe1255c9356aa38cc7cca4424f27c0a -->

Ověřený kontrakt [serverové implementace](https://github.com/biolend83/tubehaus/blob/57e3a184b1689d5f2366f4bb7b0b6a6bde3333d4/server/tubehaus_server.py#L3581) omezuje veřejné playlisty na 50 serverových stránek po nejvýše 100 položkách. Doplněk nepřeskakuje chybějící pozice ani neopakuje poslední stránku za tímto limitem. Neúplný výsledek se neuloží do Knihovny ani nezmění již hrající frontu při její přípravě. Prohlížení veřejných playlistů si zachovává dosavadní náhradní načítání přes yt-dlp. Knihovna nyní při neúplné či nedostupné odpovědi použije úplné veřejné načtení přímo z YouTube popsané níže; odesílání fronty na TV tuto novou cestu nepřidává. Nativní soukromé seznamy a Invidious používají své původní cesty. Verze nasazená na konkrétním serveru tímto není ověřena.

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:0d6e33e41372de6d2310f4bd52c4865a288f915c8eddd56ca7a44cfd75e8e4dc -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:7ce2f20f70058e516c1434010ea5ea83fe8fe654d6a60f24bbbb57ab86640550 -->

## Uložení dostupných videí z dlouhého playlistu

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:bb8d78de4cbbe50b31908cf14ca700e0af77c60c1732570fc79639521c76ed8b -->

Na výslovné přání uživatele Knihovna uloží všechna dostupná videa a upozorní na nedostupné položky. Pokud veřejný playlist nelze úplně získat ze zvoleného serveru, obnova načte přímo veřejnou stránku YouTube a sleduje pouze pokračování vlastního seznamu. Pokračování doporučení se nepoužije. Nedostupné položky musí být výslovně označené YouTube, případně musí být přítomné upozornění na skrytá nedostupná videa. Uložení vždy vyžaduje potvrzený konec vlastního seznamu. Neznámá nebo poškozená data, chyba HTTP, opakovaný token či zrušení nepublikují částečný obsah.

<!-- /coderabbit-ai-generated:v1 -->

Tím se záměrně rozšiřuje původní obnova Knihovny, která přímo YouTube nečetla a odmítala každý rozdíl v počtech. Původní obecný sběrač playlistů pro další funkce zůstává přísný. Nová cesta neextrahuje přehrávání ani titulky, nepoužívá přihlašovací cookies účtu a nemění jejich nastavení. Proběhne pouze při výslovné obnově nebo přidání veřejného playlistu; procházení a widgety dál čtou místní SQLite. Platná úplná odpověď serveru žádný nový požadavek na YouTube nepotřebuje. Soukromé seznamy účtu a mixy se do této cesty neposílají.

U playlistu `PLRrCni3xTSLA` bylo ověřeno úplné veřejné načtení 184 videí z deklarovaných 191 a upozornění na 7 nedostupných položek. Doplněk zapíše výsledek atomicky a zachová vlastní název playlistu. Po dřívějším neúspěšném přidání může zůstat prázdný dosud nenačtený odkaz; opětovné vložení stejného odkazu jej nyní doplní. Již uložené snapshoty, včetně platných prázdných, vyžadují dosavadní výslovnou akci Aktualizovat. Neúspěšné přidání již nevrací úspěšný stav.

## Chyby při obnově Knihovny

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:ca1be86bf8be1a068c078c0ee042b25fe065514d90f3b5a543da39e3e91076f7 -->

Při neúspěšné obnově doplněk zachová dosavadní uložený playlist. Log obsahuje typ chyby, číselnou pozici při zpracování (`offset`, počítáno od nuly; u obecné chyby poslední požadovaný úsek) a dostupný HTTP stav. U odmítnutých dat přidá pevný kód důvodu a očekávaný celkový počet položek (`total`, jinak `None`): `incomplete` znamená chybějící pokračování, `pagination` nesouhlasící pozice, `snapshot_size` nebo `page_size` chybný či změněný počet, `entries` nebo `row` nepoužitelnou položku, `response` nepoužitelnou odpověď a `source_limit` nebo `snapshot_limit` dosažený limit stránkování. Do této diagnostiky se nepřidávají adresy, názvy, obsah odpovědí ani texty výjimek serveru.

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:372e96b6683ef9a15af02e2d1b1d47cdeb70606ddfe15b5288ee2901f2c01f97 -->

Například `SnapshotError (reason=incomplete, offset=100, total=237)` znamená, že obnova čekala pokračování po prvních 100 položkách. Samotný takový záznam nerozhoduje, zda je příčinou doplněk nebo server. U uživatelem dodaného playlistu `PLRrCni3xTSLA` byla na skutečných veřejných odpovědích YouTube reprodukována chyba výběru tokenu v referenčním TubeHaus a rozdíl mezi deklarovanými a veřejně dostupnými položkami. Podrobnosti a meze ověření jsou v `downloads/tubehaus-playlist-diagnostika.md` v repozitáři. Verze nasazená na uživatelově serveru zatím ověřena není.

Rozpracovaná obnova se také zruší při změně hesla, SID nebo cesty API, včetně změny po načtení poslední stránky před zápisem. Porovnává se celá zachycená konfigurace; místní Knihovna zůstává oddělená podle dosavadní identity účtu a změna hesla nevytváří jinou databázi.

<!-- /coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:8e4219365019441ee24e388c17d8a057976836c37d0f676655273fc5822e231c -->

## Změna účtu během správy Knihovny

Přidání, přejmenování, odstranění, přesun i import kontrolují, zda je stále vybraný účet a server, ke kterému patří otevřená Knihovna. Změna během zadávání názvu, potvrzení nebo výběru souboru operaci zruší. Export kontroluje profil i po zápisu dočasného souboru; při zrušení jej odstraní a výsledný soubor nezveřejní. Zrušení kvůli změně profilu nezobrazuje chybové hlášení ani neobnovuje nový adresář.

Rotace hesla či SID sama nemění příslušnost místní Knihovny. Již existující kontroly načítání widgetů, přehrávací fronty a síťové obnovy zůstávají zachované. Kontroly správy neprovádějí síťové požadavky a nepřidávají práci při běžném načítání widgetu.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:0722eb4b5e978ed248392f9b6198a1730609127f3f542302cb7027b826bd4d67 -->

## Kontextové nabídky místní Knihovny

Při jednom načtení playlistu se čtyři společné akce **Přehrát vše**, **Náhodně**, **Obnovit** a **Widget** přeloží, naformátují a sestaví jednou. Jednotlivá videa dostávají samostatný seznam se stejnými příkazy, barvami a pořadím. Jiný playlist nebo další načtení připraví vlastní nabídku, včetně aktuálního jazyka. Po dokončení načítání se příprava zahodí; nevzniká další souborová cache ani síťový požadavek.

Syntetické párové měření v Pythonu 3.14.4, 200 položek, sedm párů po třiceti opakováních: počet překladů klesl z 800 na 4 a formátování menu z 200 na 1. Medián samotné přípravy menu byl 7,8126 ms před úpravou a 0,1858 ms po ní. Úplné popisky a příkazy byly shodné. Použité překlady a objekty položek jsou syntetické; nejde o měření vykreslení Kodi, načítání náhledů ani celého widgetu. Výsledek je v `downloads/tube-er-library-menu-benchmark.json`; reprodukce: `python3 tools/benchmark_library_menus.py --output /tmp/library-menus.json`.

## Čtení místní Knihovny

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

Seznam uložených playlistů získává počty videí samostatným dotazem nad existujícím SQLite indexem. Nevytváří další cache počtů; změna, import i odstranění playlistu se projeví hned. Čtení videí respektuje offset také bez zadaného limitu. Příliš vysoká stránka widgetu vrátí prázdný seznam místo přetečení databázového parametru.

Syntetické měření 101 playlistů se 100 000 videi, 30 párových opakování s měněným pořadím měření: původní seznam měl medián 9,317 ms, upravený 5,032 ms. Čtení 20 položek widgetu mělo 0,168 ms. Jde o zahřátou místní SQLite v sandboxu (Python 3.14.4 / SQLite 3.46.1), nikoli dobu vykreslení Kodi nebo načtení obrázků; výsledky závisejí na zařízení a zatížení.

Reprodukovatelný benchmark je v repozitáři: `PYTHONDONTWRITEBYTECODE=1 python3 tools/benchmark_library_reads.py`. Výsledek JSON lze uložit přes `--output <cesta>`; nepotřebuje Kodi ani requests a používá pouze dočasná syntetická data.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:d0143343bf56eb793a64b984d575a875e1adeac6b73c429167b039eacea13a77 -->

## Paměť při ukládání playlistů

Zápis úplného playlistu do místní Knihovny předává řádky SQLite postupně. Nevytváří další celý seznam databázových řádků a serializovaných náhledů. Stejný zápis používá také import zálohy. Zachovává pořadí, revize a transakci: chyba uprostřed zápisu vrátí původní data.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:3bf4d32e3f29ebe028741738d3d466287e94759fb50395b8660dacfffa0e9e53 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:47c70bae9b20ab49f91ce643638be5eba61e466ff63280e2de9bd617a95a95fd -->

Ve třech párových měřeních úplného zápisu 10 000 syntetických položek se čtyřmi náhledy klesl medián špičky Python alokací z 22 006 401 B na 10 523 939 B, přibližně o 52 %. Měření zahrnuje normalizaci, zápis i potvrzení transakce; nezahrnuje stažení playlistu ani prostředí Kodi. Podrobnosti jsou v `downloads/tube-er-library-write-benchmark.json` v repozitáři. Shodnost exportů byla ověřena po každé dvojici zápisů a návrat původního snapshotu i revize při vynucené SQLite chybě po 501 vložených řádcích. Diagnostiku přidávání dlouhých playlistů a zacházení s nedostupnými videi popisuje oddíl o úplnosti playlistu a `downloads/tubehaus-playlist-diagnostika.md`. Reprodukce: `PYTHONDONTWRITEBYTECODE=1 python3 tools/benchmark_library_writes.py --output /tmp/library-writes.json` z kořene repozitáře.

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

## Ověření a měření

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

<!-- /coderabbit-ai-generated:v1 -->

Automatické testy pokrývají cache/TTL/účty/vypnutí/zápisy, SQL stránkování, zachování snapshotu, limity widgetů, dávkové náhledy, výpadek místní služby, nastavení, ochrany pohledů, texty skladeb a dosavadní titulky i mediální proxy. Příkaz pro vývojové prostředí s requests:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Nové testy HTTP klienta potřebují Python balíček `requests`, který addon deklaruje jako Kodi závislost. V sandboxu byl pro testy použit requests 2.32.5 / urllib3 2.8.0, Python 3.14.4; Kodi a síť jsou nahrazené testovacími objekty.

Syntetický playlist 10 000 videí, 40 opakování nad zahřátou SQLite:

| Čtení | Medián | Vrácených videí | Špička Python alokací |
|---|---:|---:|---:|
| Původní celý playlist | 22,458 ms | 10 000 | 6 738 739 B |
| Nový widget | 0,485 ms | 20 | 19 651 B |
| Nová běžná stránka | 0,548 ms | 50 | 39 705 B |

V testu deseti stránek nativního playlistu klesl počet požadavků z 10 na 1. Jde o měření databáze a syntetických požadavků v sandboxu. Není to měření celé obrazovky Kodi ani rychlosti skutečného serveru. Kodi/AF3 GUI a živé přehrávání zde nebylo možné ověřit; dřívější HTTP 403 tím nejsou potvrzené jako vyřešené.
