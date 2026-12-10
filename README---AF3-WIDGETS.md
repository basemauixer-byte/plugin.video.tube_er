<!-- coderabbit-ai-generated:v1 -->

# TUBE.ER – WIDGETY ARCTIC FUSE 3

Widgety zobrazují videa a hudbu přímo na domovské obrazovce. Doporučené cesty níže platí od TUBE.ER **11.00.90** při použití serveru **TUBEHAUS**.

## JAK WIDGET NASTAVIT

1. V Arctic Fuse 3 otevři úpravu domovské nabídky a zvol položku, ke které chceš widget přidat.
2. Přidej widget, vyber vlastní cestu a vlož jednu z adres níže. Nastav název podle sebe.
3. Pro videa vyber například **Landscape Row** a začni s 12 položkami. Ulož změny a obnov domovskou obrazovku.

## DOPORUČENÉ WIDGETY

| Widget | Proč je vhodný |
|---|---|
| **ODBĚRY** | Poslední videa sledovaných kanálů. Používá cache serverového feedu a připraví jen zvolený počet karet. |
| **POKRAČOVAT VE SLEDOVÁNÍ** | Rozkoukaná videa z historie TUBEHAUS. Pozice načítá hromadně; živá a téměř dokončená videa vynechá. |
| **DOPORUČENO** | Doporučení z místních dat o přehrávání a uložených trendů. |
| **HUDBA – DOPORUČENÉ** | Přehrávatelné hudební tipy; výsledek používá cache, standardně na 12 hodin. |
| **PŘEHRÁT POZDĚJI** | Serverový Watch Later – užitečný pro videa uložená z jiného zařízení. |
| **ULOŽENÝ PLAYLIST** | Metadata čte z místní SQLite. Prohlížení widgetu samo playlist neobnovuje. |

## CESTY

```text
ODBĚRY
plugin://plugin.video.tube_er/?action=feed&widgets=true&limit=12

POKRAČOVAT VE SLEDOVÁNÍ
plugin://plugin.video.tube_er/?action=resume_widget&limit=12

DOPORUČENO
plugin://plugin.video.tube_er/?action=home_recommendations&widgets=true&limit=12

HUDBA – DOPORUČENÉ
plugin://plugin.video.tube_er/?action=music_recommendations&limit=12

HUDBA – VŠECHNY TIPY
plugin://plugin.video.tube_er/?action=music_recommendations&source=tips&limit=12

PŘEHRÁT POZDĚJI
plugin://plugin.video.tube_er/?action=playlist&playlistId=wl
```

U většiny uvedených widgetů můžeš změnit `limit=12`. Přehrát později používá počet videí nastavený pro playlisty v addonu.

Pro **uložený playlist** přidej podporovaný veřejný playlist do **KNIHOVNY** a v jeho kontextovém menu zvol **Zobrazit odkaz pro widget**. Po změnách playlistu použij **Aktualizovat**.

## RYCHLOST A OBNOVA

Začni několika widgety a 12 položkami: méně karet a obrázků znamená méně práce při načítání. U uloženého playlistu lze v nastavení Knihovny snížit kvalitu nebo vypnout náhledy. Kodi si obrázky ukládá, při prvním načtení je ale může stahovat.

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:184797c56a371241c9a28fec6629d116826193b8b25e030050707d78cea6aec4 -->

<!-- coderabbit-ai-generated:v1 -->

<!-- coderabbit-ai-generated-section:v1:d82dfa48ca0d43f67b67f0f46c6a68d86f9e3d04773d5c2e084b18acaf72e7ef -->

Odběry vyžadují přihlášený účet se sledovanými kanály. Pokračování ve sledování kontroluje nejvýše **36 posledních záznamů**. Karty slouží jako seznam rozkoukaných videí. Video se spustí od začátku bez dalšího dotazu na pozici. V kontextové nabídce lze **Odebrat z rozkoukaných** bez smazání historie. Synchronizaci historie lze zapnout v nastavení TUBE.ER.

<!-- /coderabbit-ai-generated:v1 -->

Kontextové nabídky videí zahrnují **Přehrát později** a **Odeslat stream**. Pokud je video součástí playlistu, má nabídka samostatnou akci **Odeslat playlist na zařízení**. Hudební widget nabízí **Text skladby**.

<!-- /coderabbit-ai-generated:v1 -->
