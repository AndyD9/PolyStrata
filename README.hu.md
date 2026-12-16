<h1 align="center">PolyStrata</h1>

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Türkçe](README.tr.md) · [한국어](README.ko.md) · **Magyar**

<p align="center"><b>Nagy AI-modellek futtatása a saját PC-den</b><br>
Qwen3.8-Flash-Next, Hy4-Flash, GLM 5.3 Flash, DeepSeek V4 Flash, LFM2.5, Flint, Qwen3.6, Clover, Ornith 1.5, Gemma 4, Tiel Coder, MiniCPM-V és Kolibri 1 · ingyenes és nyílt forráskódú</p>

<p align="center"><a href="https://github.com/simplexai-labs/linger"><img height="28" alt="A Linger használja" src="docs/media/used-by-linger.svg"></a></p>

<p align="center"><img src="docs/media/speed.svg" width="820" alt="Tokenek másodpercenként válaszírás közben: a Qwen3.6-35B-A3B egy 8 GB-os kártyával szerelt laptopon 106, egy RTX 4090 D-n pedig 374 token/s sebességgel ír"></p>

<p align="center"><img src="docs/media/claude-code-demo.gif" width="820" alt="Claude Code egy terminálban a PolyStrata API Monitorja mellett"><br>
<sub>Claude Code Qwen3.6-35B-A3B UD-Q3_K_M modellen, a 8 GB-os kártyával szerelt laptopon, valós időben: hozzáad egy <code>--json</code> kapcsolót egy kis programhoz, tesztet ír hozzá, majd lefuttatja a teszteket. A szerver induláskor beolvasta a Claude Code rendszerpromptját (<code>"warm_start": true</code>).</sub></p>

<p align="center"><img src="docs/media/linger-inkling-3d.gif" width="820" alt="A Linger a PolyStratán egy 3D-s falut ír"><br>
<sub><a href="https://github.com/simplexai-labs/linger">Linger</a> a PolyStratán: Inkling 2 Mini UD-Q3_K_XL a 8 GB-os kártyával szerelt laptopon, körülbelül 33 token/s sebességgel, egy low-poly falut ír egyetlen three.js fájlba, a Linger pedig megnyitja azt.</sub></p>

A PolyStrata nagy AI-modelleket futtat egy átlagos PC-n, olyan modelleket, amelyekhez általában szerver kell. Csevegnek, kódot írnak, és együttműködnek
az alkalmazásaiddal és a kódoló ágenseiddel. Semmi sem hagyja el a PC-det.

Tizennégy modellt futtat, két motorral:

- **[Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)**
  12 GB-os vagy nagyobb NVIDIA vagy AMD videokártyán, Windowson vagy Linuxon. Képeket is beolvas. A motorja a Strata projekté, változtatás nélkül.

A másik tizenhárom egy a PolyStratához írt motoron fut, egy NVIDIA kártyával vagy [kettővel](docs/MULTI_GPU.md#the-strata-poly-models): Linuxon, és a GLM 5.3 Flash és a
DeepSeek V4 Flash kivételével Windowson is. Kísérleti jellegűek: futottak egy 32 GB-os kártyával szerelt PC-n, a kisebb modellek közül kilenc egy 8 GB-os kártyával szerelt laptopon is,
  a Groot pedig egy 8 GB-os RTX 5060-nal szerelt PC-n.

- **[GLM 5.3 Flash](docs/models/glm.md)**, a legnagyobb: 79-114 GB-os fájl, amelynek a nagy része RAM-ban marad.
- **[DeepSeek V4 Flash](docs/models/deepseek.md)**, 91 GB-os fájl, amelynek a nagy része szintén RAM-ban marad. Egy beszélgetésre való emlékezete
  kicsi: egy 128K kontextus 0.7 GB-tal több VRAM-ot igényel, mint egy 32K kontextus.
- **[LFM2.5-24B-A2B](docs/models/lfm25.md)** a Liquid AI-tól, 11-25 GB-os fájl. Rétegeinek nagy részében nincs attention, így egy
  hosszú beszélgetés kevés VRAM-ot igényel: egy 128K kontextus 2 GB-tal többet igényel, mint egy 32K. A licence csak olyan cégek számára
  engedélyezi a kereskedelmi felhasználást, amelyek éves árbevétele kevesebb mint 10 millió dollár.
- **[Flint 40B-A2.5B](docs/models/flint.md)** a Recursive-től, kódoló ágensekhez készült: 18-42 GB-os fájl. Rétegeinek nagy része
  csak 513 tokennyire néz vissza, így egy hosszú beszélgetés kevés VRAM-ot igényel: egy 128K kontextus 2.6 GB-tal többet igényel, mint egy 32K.
- **[Qwen3.6-35B-A3B](docs/models/qwen36.md)**, 13-23 GB-os fájl. Képeket is beolvas.
- **[Groot 19B-A3B 261023](docs/models/groot.md)**, kísérleti telepítési integráció Bartowski három kvantálásához,
  Q4_K_M, Q6_K és Q8_0 (12.5-20.2 GB), MTP-vel és opcionális képprojektorral. A Q4_K_M szöveges módja futott egy
  8 GB-os RTX 5060-on és egy RTX 5090-en Linux alatt; a képek, a Q6_K és a Q8_0 még tesztelésre várnak.
- **[Inkling 2 Mini](docs/models/inkling.md)** a Thinking Machines-tól, kísérleti: 9-18 GB-os fájl. Futott
  Linuxon egy 32 GB-os NVIDIA kártyával és Windowson egy 8 GB-os laptopkártyával. Képeket is beolvas, egyszerre egy kérést kezelve.
- **[Clover-35B-A3B-Preview](docs/models/clover.md)** a DiffuSpace-től, a Qwen3.6-35B-A3B továbbtanítva arra, hogy egyszerre egy
  tokenblokkot is tudjon írni: 13-21 GB-os fájl. Csak szöveget olvas be.
- **[Ornith 1.5](docs/models/ornith.md)**, amelynek a Qwen3.6-35B-A3B architektúrája és más súlyai vannak: 14-24 GB-os fájl. Képeket
  is beolvas.
- **[Gemma 4 26B-A4B](docs/models/gemma4.md)**, 11-17 GB-os fájl. Képeket is beolvas.
- **[Tiel Coder 35B-A3B](docs/models/tiel.md)**, az Ornith 1.5 kódoló ágensekhez kvantálva peculiar-ragdoll által: 14-23 GB-os fájl. Képeket
  is beolvas.
- **[MiniCPM-V 4.7 35B-A3B](docs/models/minicpmv.md)** az OpenBMB-től, amelynek a Qwen3.6-35B-A3B architektúrája és saját súlyai
  vannak, képek beolvasására készült: 16-29 GB-os fájl.
- **[Kolibri 1](docs/models/kolibri.md)** az Aleph Alpha-tól, amely németül is ír az angol mellett: 29-48 GB-os fájl,
  amelynek a nagy része egy kis kártya mellett RAM-ban marad.
- **[Hy4-Flash](https://github.com/Niko1221/Strata/releases/tag/v0.2.18)** a Tencenttől, 220B-A12B, a Strata projekt saját motorján (`strata-hy4`): 130-181 GB-os fájl,
  64 GB RAM-tól egy 8 GB-os kártyával. Képeket is beolvas.
- **[Qwen4-35B-A3B](docs/models/qwen4.md)** a Qwentől, 35B-A3B (40 réteg + PLE n-gram táblázat), a `strata-poly` motoron (`--family qwen4`, Windows/Linux CUDA és HIP, valamint macOS Apple Silicon Metal):
  24.5-62.3 GB az Unsloth Dynamic GGUF-jei között (16-48 GB RAM), kompakt gondolkodással, eszközhívással, látással, beágyazott MTP-vel és DFlash2-vel (mért értékek: akár 305 token/s RTX PRO 6000 Blackwell `UD-Q4_K_XL` esetén, 314 token/s RTX 4090 D `UD-IQ2_XS` esetén, 72 token/s RTX 5060 Laptop 8 GB esetén, és 158 token/s Apple M5 Ultra Metal esetén; AMD HIP forráskód szinten hordozható, hardveres futtatás még hátravan).
  Az ISTA-DASLab ugyanannak a modellnek a 2-3 bites GSQ-RCO buildjei a `--family qwen4-gsq` kapcsolóval érhetők el (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S; méretüket a rögzített fejlécekből olvassuk ki, és a saját hardverünkön még nem mértük meg őket).
  Az UkisAI ugyanannak a modellnek a Swift finomhangolása, ugyanazokban a 2-3 bites buildekben, a `--family qwen4-gsq-swift` kapcsolóval érhető el (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S; méretüket a rögzített fejlécekből olvassuk ki, és a saját hardverünkön még nem mértük meg őket).

A szerver futás közben is tud váltani a telepített modellek között ([hogyan](docs/BACKENDS.md#changing-the-model)).

A PolyStratát [VecSzn](https://github.com/VecSzn) hozta létre.
A PolyStrata Niko1221 [Strata](https://github.com/Niko1221/Strata) projektjére épül.
Miért külön repo, AMD és kisebb kártyák, finomhangolások és egyéb kérdések: [GYIK](docs/FAQ.md).

## Milyen gyors?

Egy token körülbelül ¾ szó.

- **Válaszokat ír:** milyen gyorsan jelenik meg a válasz egy rövid csevegésben. 60 token másodpercenként gyorsabb, mint ahogy olvasni tudsz.
- **Beolvassa a promptodat:** milyen gyorsan veszi át, amit küldesz (egy dokumentumot, kódot vagy egy csevegési előzményt).

A táblázat azt a méretet adja meg token/másodpercben, amelyet a telepítő az egyes modellekhez választ. Minden méret számai, a llama.cpp-vel való összehasonlítás és a mérés módja az egyes modellek oldalán található.

| Modell | Laptop 8 GB-os kártyával<br>ír / olvas | RTX 4090 D<br>ír / olvas | Minden méret |
| --- | ---: | ---: | --- |
| LFM2.5-24B-A2B | 86 / 4,035 | 365 / 16,669 | [LFM2.5](docs/models/lfm25.md) |
| Flint 40B-A2.5B | 64 / 2,643 | 166 / 6,301 | [Flint](docs/models/flint.md) |
| Qwen3.6-35B-A3B | 106 / 2,483 | 374 / 10,672 | [Qwen3.6](docs/models/qwen36.md) |
| Clover-35B-A3B-Preview | 83 / 2,242 | 250 / 9,891 | [Clover](docs/models/clover.md) |
| Ornith 1.5 | 87 / 2,362 | 273 / 10,038 | [Ornith](docs/models/ornith.md) |
| Gemma 4 26B-A4B | 92 / 2,187 | 281 / 7,575 | [Gemma 4](docs/models/gemma4.md) |
| Tiel Coder 35B-A3B | 89 / 2,517 | 311 / 10,774 | [Tiel Coder](docs/models/tiel.md) |
| MiniCPM-V 4.7 35B-A3B | 79 / 2,263 | 263 / 10,121 | [MiniCPM-V](docs/models/minicpmv.md) |
| Kolibri 1 | 66 / 851 | 157 / 3,276 | [Kolibri 1](docs/models/kolibri.md) |
| GLM 5.3 Flash | nem fut: 32 GB-os kártya kell hozzá | nem fut: 68 GB RAM kell hozzá | [GLM](docs/models/glm.md) |
| DeepSeek V4 Flash | nem fut: 32 GB-os kártya kell hozzá | nem fut: 80 GB RAM kell hozzá | [DeepSeek](docs/models/deepseek.md) |
| Inkling 2 Mini | 53 / 892 | 221 / 3,106 | [Inkling 2 Mini](docs/models/inkling.md) |
| Groot 19B-A3B 261023 | 97 / 2,785 | 330 / 10,919 | [Groot](docs/models/groot.md) |
| Hy4-Flash | nem fut: 64 GB RAM kell hozzá | nem fut: 64 GB RAM kell hozzá | [Hy4-Flash](https://github.com/Niko1221/Strata/releases/tag/v0.2.18) |

Laptop: RTX 4070 Laptop (8 GB), Core i7-14700HX, 32 GB RAM. Munkaállomás: RTX 4090 D (24 GB), Xeon Gold 6330, 62 GB RAM. A Flint a laptopon UD-Q3_K_XL, az a méret, amelyet a telepítő 32 GB RAM mellett választ, a munkaállomáson pedig UD-Q4_K_XL. A Kolibri 1 mindkettőn Q2_K.

A Qwen3.8-Flash-Next és a Hy4-Flash a Strata projekt motorjain fut, és az a projekt mérte meg őket. Qwen3.8-Flash-Next egy RTX 5070-nel (12 GB) és 64 GB RAM-mal szerelt PC-n: IQ2_XS 79 token/s sebességgel ír, és egy 32K promptot 2,090 token/s sebességgel olvas be ([minden méret](docs/models/qwen38.md)). Hy4-Flash egy RTX 5090-en: 90-111, és egy 128K promptot 1,694 token/s sebességgel olvas be ([a kiadása](https://github.com/Niko1221/Strata/releases/tag/v0.2.18)).

A PolyStrata saját motorjának tizenhárom modelljét a saját benchmarkjával mértük meg, amelyet te is lefuttathatsz a PC-den:
`python polystrata.py benchmark --model <name> --prompt-tokens 24000`
([mit küld és mit ír ki](docs/BACKENDS.md#benchmark)).
Mit mértek mások a saját kártyájukon, és hogyan hasonlíthatod össze a llama.cpp-vel a sajátodon:
[közösségi eredmények](docs/COMMUNITY_BENCHMARKS.md#the-models-polystrata-adds).
A laptopon a PolyStrata 2.7-3.5-ször olyan gyorsan olvasta be a promptokat, mint a llama.cpp b11540, és 1.5-1.8-szor olyan gyorsan
írt, a Qwen3.6-tal és a Tiel Coderrel ([a két futtatás](docs/COMMUNITY_BENCHMARKS.md#comparing-with-llamacpp)).

## Mennyi RAM-ot tart fenn

A 0.1.45-poly.7 óta a tizenhárom modell motorja kevesebb RAM-ot tart fenn: már nem tartja meg a modellfájl azon
részeit, amelyek már a videokártyán vannak. A laptopon a Qwen3.6-35B-A3B egy 32,000 tokenes prompt után 17.9 GiB-ot
tartott fenn a 0.1.45-poly.6-tal, most pedig 13.1 GiB-ot, és ugyanolyan gyorsan ír. Linux alatt 17.8-ról 12.6 GiB-ra
csökkent.

Ahhoz, hogy kevesebbet tartson fenn, add hozzá a `"--ram-experts-mib", "6144"` értéket a `strata-<model>.json`
`"args"` listájához ([hol](docs/INSTALL.md#where-things-are-stored)), és indítsd újra. A motor ekkor ennyi MiB
RAM-ot tart fenn a VRAM-on kívül maradó expertek számára, válaszadás közben is, és ezt induláskor jelzi is. A többiek
a rendszer fájlgyorsítótárában maradnak, ahol a többi programod elveheti ezt a memóriát, és onnan olvassa be őket,
amikor egy tokennek szüksége van rájuk. Ahol az expertek elférnek a szabad RAM-ban, alapértelmezés szerint ki van
kapcsolva, mert lassabban ír, és még dolgozunk ezen; ahol nem férnek el, a motor magától bekapcsolja (lásd alább). A
laptopon (RTX 4070 Laptop 8 GB, 32 GB RAM, Windows 11), Qwen3.6-35B-A3B UD-Q3_K_M:

| | alapértelmezett | `--ram-experts-mib 6144` |
| --- | ---: | ---: |
| A motor által betöltés után fenntartott RAM | 11.7 GiB | **6.5 GiB** |
| legfeljebb írás közben: rövid csevegés / 32K prompt után | 14.3 / 14.0 GiB | **6.7 / 7.3 GiB** |
| kérések között | 12.8 GiB | **7.1 GiB** |
| Írás, token/s: az első rövid csevegés | 71.6 | 69.4 (3%-kal lassabb) |
| a 32K prompt után | 65.4 | 63.7 (3%-kal lassabb) |
| egy rövid csevegés ezután | 84.2 | 72.9 (13%-kal lassabb) |
| egy hosszú válasz (rövid csevegés 1,024 tokenje) | 90.6 | 78.3 (14%-kal lassabb) |

Ebben a futtatásban más programok lefoglalták a kártya VRAM-jának egy részét, ezért mindkét oszlop lassabban ír,
mint szabad kártyával. Két másik futtatásban 6-8%-kal lassabban írt a 32K prompt után, és 8-10%-kal lassabban az
azt követő csevegésben. Linux alatt (egy körülbelül 8 GB-ra korlátozott RTX PRO 6000 esetén) 12.3-14.3 helyett
7.0-7.7 GiB-ot tartott fenn, és 7-14%-kal lassabban írt. Ha az expertgyorsítótár változatlan marad, ahogyan egy
kiadást ellenőrzünk, a válaszok tokenről tokenre megegyeznek.

Amikor a VRAM-on kívül lévő expertek nem férnek el a szabad RAM-ban, a motor most a leggyakrabban használtakat
tartja fenn egy, annál a RAM-nál 4 GiB-tal kisebb keretben, a többit pedig az SSD-ről olvassa be, amikor egy
tokennek szüksége van rájuk; ezt induláskor jelzi is. Korábban mindet leképezte, és a rendszer oldalhibánként
olvasta vissza őket. Egy konténer memóriakorlátja is számít. Linux alatt mérve, egy körülbelül 8 GB-ra korlátozott
RTX PRO 6000-en, a motort 12 GB, illetve 10 GB RAM-ra korlátozva - amennyi egy 16 GB-os PC-n marad számára -, és a
modellfájllal minden indításkor a fájlgyorsítótáron kívül: Qwen3.6-35B-A3B UD-Q3_K_M, token/s az első rövid
csevegésben, egy 24,000 tokenes prompt után és az azt követő rövid csevegésben.

| RAM a motornak | minden expert leképezve (korábban) | a keret, amelyet most használ |
| --- | ---: | ---: |
| 12 GB | 51 / 75-78 / 94-98 | **57-60 / 77-85 / 131-139** |
| 10 GB | 39 / 48 / 69 | **51 / 64 / 92** |

Korlát nélkül ugyanez a gép 63 / 169 / 203-at ír. Windowson nem mérték, ahol ugyanaz a kód fut.
A `"--ram-experts-mib", "-1"` minden expertet leképezve tart, mint korábban.

Fordítva, a `"--lock-experts"` a VRAM-on kívüli experteket a RAM-ban tartja, így a rendszer nem adhatja oda a
memóriájukat más programoknak, hogy aztán a motornak később újra az SSD-ről kelljen beolvasnia őket. Egy NVIDIA
kártyán a motor betöltéskor rögzített (pinned) memóriába másolja őket, amelyet a rendszer nem lapoz ki, és amelyet
az `ulimit -l` sem korlátoz, egy később a VRAM-ból kikerülő expertet pedig kérések között másol be a modellfájlból.
Ahol nem készít ilyen másolatot (AMD kártya, Mac, kártyák között megosztott rétegek, túl kevés szabad RAM), ott
helyette a modellfájl lapjait zárolja; Linux alatt ez az `ulimit -l` korlátnál megáll, és a motor indulási sora
megadja a korlátot és azt, hogyan emelheted meg.

A motornak a promptok olvasásához is 350-400 MiB-tal kevesebb VRAM-ra van szüksége: az expertgyorsítótár veszi át
(a Qwen3.6 2,444 helyett 2,712 expertet tart a VRAM-ban), vagy a `--vram-reserve-mib` más programoknak hagyja.
Hogyan működik, és hogyan mérték: [docs/BACKENDS.md](docs/BACKENDS.md#less-of-the-pcs-ram-and-vram).

## Amire szükséged van

| Modell | Videokártya | RAM (a telepítő szerinti méret) | Lemez | Rendszer |
| --- | --- | --- | --- | --- |
| [Qwen3.8-Flash-Next](docs/models/qwen38.md) | NVIDIA RTX 20-50 sorozat, vagy AMD RX 6800 / 6900, RX 7700 XT / 7800 XT / 7900 XT / XTX, RX 9060 XT / 9070 / 9070 XT, Radeon AI PRO R9700; 12 GB vagy több | 32 GB vagy több; 64 GB-tal minden méret fut | körülbelül 80 GB | Windows, Linux |
| [GLM 5.3 Flash](docs/models/glm.md) | NVIDIA RTX 20 sorozat vagy újabb; csak 32 GB-os kártyán futtatták | 96 GB egy 32 GB-os kártya mellett | 79-114 GB, SSD-n | Linux |
| [DeepSeek V4 Flash](docs/models/deepseek.md) | ugyanaz, mint fent | 72 GB egy 32 GB-os kártya mellett | 91 GB, SSD-n | Linux |
| [LFM2.5-24B-A2B](docs/models/lfm25.md) | NVIDIA RTX 20 sorozat vagy újabb, 8 GB vagy több | körülbelül 20 GB egy 8 GB-os kártya mellett | 11-25 GB | Windows, Linux, Mac (béta) |
| [Flint 40B-A2.5B](docs/models/flint.md) | ugyanaz, mint fent | körülbelül 22 GB egy 8 GB-os kártya mellett | 18-42 GB | Windows, Linux |
| [Qwen3.6-35B-A3B](docs/models/qwen36.md) | ugyanaz, mint fent; AMD bétaként | körülbelül 21 GB egy 8 GB-os kártya mellett | 13-23 GB | Windows, Linux, Mac (béta) |
| [Clover-35B-A3B-Preview](docs/models/clover.md) | NVIDIA RTX 20 sorozat vagy újabb, 8 GB vagy több | körülbelül 20 GB egy 8 GB-os kártya mellett | 13-21 GB | Windows, Linux |
| [Ornith 1.5](docs/models/ornith.md) | ugyanaz, mint fent; AMD bétaként | körülbelül 22 GB egy 8 GB-os kártya mellett | 14-24 GB | Windows, Linux |
| [Gemma 4 26B-A4B](docs/models/gemma4.md) | ugyanaz, mint fent; AMD bétaként | körülbelül 18 GB egy 8 GB-os kártya mellett | 11-17 GB | Windows, Linux |
| [Tiel Coder 35B-A3B](docs/models/tiel.md) | ugyanaz, mint fent; AMD bétaként | körülbelül 21 GB egy 8 GB-os kártya mellett | 14-23 GB | Windows, Linux |
| [MiniCPM-V 4.7 35B-A3B](docs/models/minicpmv.md) | ugyanaz, mint fent; AMD bétaként | körülbelül 25 GB egy 8 GB-os kártya mellett | 16-29 GB | Windows, Linux |
| [Kolibri 1](docs/models/kolibri.md) | NVIDIA RTX 20 sorozat vagy újabb, 8 GB vagy több | körülbelül 33 GB egy 8 GB-os kártya mellett | 29-48 GB | Windows, Linux |
| [Groot 19B-A3B 261023](docs/models/groot.md) (kísérleti) | megosztott CUDA/HIP backendek; Q4_K_M szöveges futtatás egy 8 GB-os RTX 5060-on (mért csúcs: 7.05 GiB VRAM, 21.8 GiB RAM) | körülbelül 17 GB egy 8 GB-os kártya mellett Q4_K_M-hez, a telepítő illeszkedési becslése | 12.5-20.2 GB; a képek további 0.9 GB-ot adnak hozzá | Windows, Linux; a képek, a Q6_K és a Q8_0 nem tesztelt |
| [Inkling 2 Mini](docs/models/inkling.md) (kísérleti) | NVIDIA, 8 GB vagy több; futott már RTX 4090 D-n és RTX 4070 Laptopon (8 GB, UD-Q3_K_XL) | körülbelül 21 GB egy 8 GB-os kártya mellett UD-Q4_K_XL-hez, a telepítő becslése | 9-18 GB | Windows, Linux, Mac (béta) |
| [Hy4-Flash](https://github.com/Niko1221/Strata/releases/tag/v0.2.18) (a Strata projekt motorja) | NVIDIA V100-tól RTX 50-ig, 8 GB vagy több; AMD RX 6000-től 9000-ig és Strix Halo; Intel Arc | 64 GB vagy több az SQ-64-hez, 96 GB az SQ-96-hoz, 128 GB az SQ-128-hoz | 130-181 GB, SSD-n | Windows, Linux, Mac |

A RAM a telepítő becslése; egy nagyobb kártyához kevesebb kell. A telepítő minden mást beállít: Windowson készen
letölti a motort, és csak AVX2 nélküli processzoron, a PolyStrata saját modelljeihez AMD kártyán, vagy akkor
fordítja le a PC-den, ha a példányod motorja újabb a legfrissebb kiadásnál, felajánlva az eszközök telepítését. Két
vagy három kártya megoszthat egy modellt ([több GPU](docs/MULTI_GPU.md)). Régebbi videokártyák, Intel Arc, Apple
Silicon Mac-ek (Qwen3.8-Flash-Next, valamint Qwen3.6, LFM2.5 és Inkling 2 Mini bétaként), Strix Halo és régebbi,
AVX2 nélküli processzorok: [a teljes lista](docs/INSTALL.md#what-you-need). Minden modell kártyája, RAM-ja és
méretei részletesen a saját oldalán találhatók.

Hogy a Qwen3.6-nak, a Clovernek, az Ornith 1.5-nek, a Gemma 4-nek, a Tiel Codernek és a MiniCPM-V-nek egyenként
mire van szüksége, és hogyan ellenőrizték: [docs/BACKENDS.md](docs/BACKENDS.md#install).

## Telepítés

### Hagyd, hogy az AI-d állítsa be

Használsz AI kódoló asszisztenst (Claude Code, Cursor, Codex, GitHub Copilot, ...)? Illeszd be neki ezt:

```text
Set up PolyStrata on this PC for me: https://github.com/simplexai-labs/PolyStrata - follow docs/AI_SETUP.md in that repository.
```

Ellenőrzi a videokártyádat, a RAM-odat és a lemezedet, és kiválasztja a hozzá illő modellt. Aztán telepíti és elindítja, és elmondja,
hogyan csatlakoztasd az alkalmazásaidat. Az AI eszközök a PolyStratát az
[MCP szerverén](docs/MCP_SERVER.md) keresztül is tudják telepíteni, indítani és leállítani.

### Vagy csináld magad

[Töltsd le a PolyStratát](https://github.com/simplexai-labs/PolyStrata/archive/refs/heads/main.zip) és csomagold ki (vagy `git clone`-ozd).
**Windows:** kattints duplán a **`START-HERE.bat`** fájlra. **Linux:** futtasd a **`./setup.sh`** parancsot a PolyStrata mappában.

**Mac (Apple Silicon, M1-től M5-ig, macOS 15 vagy újabb):** telepítsd egyszer az Apple Command Line Tools csomagot
(`xcode-select --install` a Terminalban; maga az Xcode nem kell). Aztán nyiss Terminalt a PolyStrata mappában, és futtasd a
**`./setup.sh`** parancsot. Ez a Maceden építi fel a Mac motort (kb. 7 perc), ugyanazokat a kérdéseket teszi fel, letölti a modellt
és elindítja. Legközelebb a `./setup.sh` azonnal elindítja. Melyik méret fér el a Maceden, és mennyire gyors:
[docs/MAC.md](docs/MAC.md). Alapértelmezetten a Qwen3.8-Flash-Next modellt állítja be. A `./setup.sh --family qwen36` vagy `--family lfm25`
helyette a Qwen3.6 vagy az LFM2.5 modellt állítja be, a strata-poly Metal motorján, bétaként: egy M5 Ultrán a Qwen3.6 UD-Q2_K_XL
134 token/mp sebességgel írt egy rövid csevegésben, és egy 3,768 tokenes promptot 2,978 token/mp sebességgel olvasott be. A `--family inkling` ugyanígy állítja be az Inkling 2
Mini modellt: az M5 Ultrán az UD-Q3_K_XL 105 token/mp sebességgel írt egy rövid csevegésben, egy 32,768 tokenes promptot 2,442
token/mp sebességgel olvasott be, és utána 107 token/mp sebességgel írt; a képeket a CPU-n olvassa. A telepítő Macen a GLM, DeepSeek, Ornith, Gemma
4, Tiel Coder és MiniCPM-V modelleket is felajánlja, de ezeket ott a valódi súlyokkal még nem futtatták. A Kolibri, Flint és
Clover NVIDIA vagy AMD kártyát igényel.

A telepítő megtalálja a kártyádat, és beállítja a hozzá való motort. Feltesz néhány kérdést:

- melyik modellt és melyik méretet,
- mennyi kontextust (mennyi szöveget tartson észben a modell),
- olvasson-e képeket (a GLM 5.3 Flash, DeepSeek V4 Flash, LFM2.5, Flint, Clover és Kolibri 1 egyet sem olvas).

Nyomj Entert minden alkalommal az ajánlott válaszért. Aztán letölti a modellt (kb. 70 GB a Qwen3.8-Flash-Next esetében,
79-114 GB a GLM 5.3 Flash, 91 GB a DeepSeek V4 Flash, 29-48 GB a Kolibri 1, 11-42 GB a másik nyolc esetében) és elindítja. Ha a letöltés leáll, futtasd újra:
onnan folytatja, ahol abbahagyta. Amikor a modell készen áll, az API-ja a `http://127.0.0.1:8080/v1` címen érhető el.
Ha szeretnél egy alkalmazást, amellyel cseveghetsz vele, a [Lingert](https://github.com/simplexai-labs/linger) ajánljuk. Bármely alkalmazás, amely
az OpenAI vagy Anthropic API-t beszéli, szintén működik.

Mind a tizennégy szerepel a telepítő modellistájában. A `./setup.sh --family glm`, `deepseek`, `lfm25`, `flint`, `qwen36`, `clover`, `ornith`,
`gemma4`, `tiel`, `minicpmv`, `kolibri`, `groot` vagy `inkling` egyenesen az egyikhez visz ([mit kérdez és mit ír](docs/GLM.md#install)).

> **Amíg a modell indul, a PC-d 1-3 percig lassú lehet vagy nem válaszolhat** (első alkalommal a legtovább).
> A PolyStrata 35-55 GB-ot tölt be a RAM-odba, és egy részét lefoglalja a videokártya számára. Ez normális. Várj, és ne
> zárd be az ablakot. Az ablak mutatja, mit csinál a PolyStrata.

**Legközelebb** futtasd újra a `START-HERE.bat` fájlt (vagy a `./setup.sh` parancsot). Azonnal elindul, és semmit sem tölt le kétszer. Zárd be
az ablakát a modell leállításához. Az `UPDATE.bat` (`./setup.sh --update`) frissíti a PolyStratát anélkül, hogy elindítaná.
Ha a 0.1.45-poly.10 vagy régebbi verzióról jössz: a telepítő fájljai átköltöztek a `terminal/` mappába ([mit kell megváltoztatni](docs/INSTALL.md#coming-from-0145-poly10-or-older)).
Frissítés, több kártya, hová kerülnek a fájlok és minden beállítás: [docs/INSTALL.md](docs/INSTALL.md).

**Gyors a PC-den?** Futtasd a `tools/BENCH.bat` fájlt (`tools/bench.sh`): kb. 5-10 perc, megméri a csevegést, a 4K/16K promptokat és egy ügynökstílusú munkamenetet a saját beállításaiddal, és megosztható jelentést ír ([hogyan](docs/COMMUNITY_BENCHMARKS.md#run-the-benchmark)).

## Melyik modellt válasszam?

Ugyanaz a modell több méretben is elérhető, jobban vagy kevésbé tömörítve: a kisebb méretek gyorsabbak és kevesebb RAM-ot igényelnek, a nagyobbak közelebb állnak az eredetihez. A telepítő Enter megnyomásakor választ egyet a RAM-odhoz és a kártyádhoz; másik mérethez add hozzá a `--model <size>` kapcsolót a telepítéskor.

| Modell | A telepítő ezt veszi | Kevesebb RAM-mal | Név szerint |
| --- | --- | --- | --- |
| [Qwen3.8-Flash-Next](docs/models/qwen38.md) | 32 GB RAM: Coder; 48-64 GB: IQ2_XS; 96 GB vagy több: IQ3_S |  | Q2_0, IQ3_XXS, Unsloth 4-8 bites fájljai |
| [GLM 5.3 Flash](docs/models/glm.md) | 3.0BIT | UD-IQ2_XXS, majd REAP50-Q3_K_M |  |
| [DeepSeek V4 Flash](docs/models/deepseek.md) | UD-IQ2_XXS (az egyetlen méret) |  |  |
| [LFM2.5-24B-A2B](docs/models/lfm25.md) | UD-Q4_K_XL | UD-Q3_K_XL | QAD-Q4_0, UD-Q6_K_XL, Q8_0 |
| [Flint 40B-A2.5B](docs/models/flint.md) | UD-Q4_K_XL kb. 40 GB RAM-tól | UD-Q3_K_XL | UD-Q6_K_XL, Q8_0 |
| [Qwen3.6-35B-A3B](docs/models/qwen36.md) | UD-Q3_K_M | UD-Q2_K_XL | UD-Q4_K_M |
| [Clover-35B-A3B-Preview](docs/models/clover.md) | Q3_K_M | APEX-I-NANOPLUS | Q4_K_M |
| [Ornith 1.5](docs/models/ornith.md) | APEX-I-COMPACT | APEX-I-MINI | APEX-I-QUALITY |
| [Gemma 4 26B-A4B](docs/models/gemma4.md) | UD-Q3_K_M | UD-Q2_K_XL | UD-Q4_K_M, QAT-UD-Q4_K_XL |
| [Tiel Coder 35B-A3B](docs/models/tiel.md) | UD-Q3_K_XL | UD-IQ3_XXS | UD-Q4_K_XL |
| [MiniCPM-V 4.7 35B-A3B](docs/models/minicpmv.md) | Q4_K_M | mix_q3gud_im | Q6_K |
| [Kolibri 1](docs/models/kolibri.md) | Q4_K_M kb. 48 GB RAM-tól | Q2_K | Q3_K_M |
| [Groot 19B-A3B 261023](docs/models/groot.md) | Q4_K_M | - | Q6_K, Q8_0 |
| [Inkling 2 Mini](docs/models/inkling.md) | UD-Q4_K_XL | UD-Q3_K_XL | UD-Q2_K_XL |
| [Hy4-Flash](https://github.com/Niko1221/Strata/releases/tag/v0.2.18) | SQ-64 64 GB RAM-tól, SQ-96 96 GB-tól, SQ-128 128 GB-tól |  |  |

Hogy mi az egyes méretek lényege, mekkora a letöltésük, mennyi RAM kell nekik más kártyák mellett, és mennyire közelítik meg a legnagyobbat: az egyes modellek oldala, amelyre a táblázatból a "Mennyire gyors?" rész alatt linkelünk.
## Használat

Mind a tizennégy modell ugyanúgy használható, ugyanazon az API-n keresztül.

<p align="center"><a href="https://github.com/simplexai-labs/linger"><img src="docs/media/linger-desktop.jpg" width="900" alt="Linger egy Macen: egy csevegőszoba, ahol az ügynökök beszámolnak a munkájukról, mellettük a Chrome-ablakokkal, amelyekben dolgoznak"></a><br>
<sub><a href="https://github.com/simplexai-labs/linger">Linger</a>: több ügynök osztozik egy számítógépen és azon a böngészőn, amelybe már be vagy jelentkezve. Kép a Linger projektből.</sub></p>

- **Személyes ügynökként:** a [Lingert](https://github.com/simplexai-labs/linger) ajánljuk. Töltsd le Macre
  (Apple silicon), Windowsra vagy Linuxra [a legújabb kiadásából](https://github.com/simplexai-labs/linger/releases/latest).
- **Terminálban:** a `python polystrata.py --model <name>` parancs a PolyStrata mappájában egy telepített modellel cseveg, a
  `--list-models` pedig kilistázza őket ([továbbiak](docs/INSTALL.md#the-terminal)).
- **A böngészőben:** a `http://127.0.0.1:8080` címen élőben követheted a modell és a GPU/CPU/RAM állapotát a **Monitor**
  felületen, a **Requests** bekapcsolás után külön lapon nyitja meg az
  [API-kérések figyelőjét](docs/DETAILS.md#api-request-monitor), az **About** alatt pedig a beállítások és a címek
  találhatók. Ha több modell van telepítve, a felül lévő listával válthatsz közöttük.
- **Az alkalmazásaid és kódoló ügynökeid:** adj hozzá egy "OpenAI-compatible" szolgáltatót ezzel az alap-URL-lel:
  **`http://127.0.0.1:8080/v1`**. Bármilyen API-kulcs és bármilyen modellnév működik.
  - Az Anthropic API-ját használó alkalmazások: `http://127.0.0.1:8080/v1/messages` (Claude Code:
    `ANTHROPIC_BASE_URL=http://127.0.0.1:8080`, és `"anthropic_thinking": "on_request"` a `strata-<model>.json` fájlban
    ([miért](docs/FAQ.md#can-i-use-it-with-claude-code-codex-or-other-apps))).
  - A Codex CLI és az OpenAI Responses API-t használó egyéb alkalmazások: `/v1/responses`
    ([beállítás](docs/DETAILS.md#the-responses-api-and-codex-cli)).
- **Gondolkodás:** válaszd az **off, low, medium vagy high** lehetőséget az alkalmazásod "reasoning effort" beállításában. Az off a
  leggyorsabb. A high a legjobb a nehéz kérdésekhez.
- **A telefonodról vagy egy másik PC-ről:** `START-HERE.bat --setup --host 0.0.0.0 --api-key <secret>`. Mindig állíts be kulcsot.

Amiben különböznek:

| | Qwen3.8-Flash-Next | GLM 5.3 Flash | DeepSeek V4 Flash | LFM2.5-24B-A2B | Flint 40B-A2.5B | Kolibri 1 | Qwen3.6-35B-A3B, Clover-35B-A3B-Preview, Ornith 1.5, Gemma 4 26B-A4B, Tiel Coder 35B-A3B, MiniCPM-V 4.7 35B-A3B |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Képek** | A beállítás során válaszolj igennel az "Images?" kérdésre. Ezután csatolj képeket az alkalmazásodban. 24 GB-nál kevesebb grafikus memóriával a képkódoló a processzoron fut, NVIDIA és AMD esetén egyaránt. | Még nem. | Csak szöveget olvas. | Csak szöveget olvas. | Csak szöveget olvas. | Csak szöveget olvas. | A beállítás során válaszolj igennel az "Images?" kérdésre, majd ugyanúgy, mint a Qwen3.8-Flash-Next esetében. 16 GB-nál kisebb kártyán a képkódoló a processzoron fut, és egy kép néhány másodpercet vesz igénybe. A Clover csak szöveget olvas. |
| **Több kérés** | Alapértelmezés szerint egyszerre egy, a többi vár. A `"parallel": 2` egyszerre többre válaszol ([BATCHING.md](docs/BATCHING.md)); egy 12 GB-os kártyán minden válasz lassabb lesz. | Egyszerre egy, a többi vár. | Egyszerre egy, a többi vár. | Egyszerre egy, a többi vár. | Egyszerre egy, a többi vár. | Egyszerre egy, a többi vár. | Egyszerre egy, a többi vár. |
| **Több beszélgetés** | Alapértelmezés szerint több is a RAM-ban marad, ha van hely, így a folytató üzenetek és a felváltva dolgozó ügynökök másodpercek alatt elindulnak ([részletek](docs/DETAILS.md#conversation-cache)). | Az utolsó marad meg. A beállítás megkérdezi, hogy több is maradjon-e a RAM-ban, hogy egy ügynök és az alügynökei úgy váltsák egymást, hogy a promptjaikat ne kelljen újra beolvasni ([hogyan](docs/GLM.md#several-conversations-at-once)). | Mint a GLM 5.3 Flash. | Mint a GLM 5.3 Flash. | Mint a GLM 5.3 Flash. | Mint a GLM 5.3 Flash. | Mint a GLM 5.3 Flash. |
| **Hosszú promptok** | Egy csevegés első üzenetét teljes egészében beolvassa, körülbelül 1 perc 30,000 tokenenként. | Az első üzenetet teljes egészében beolvassa, körülbelül 40 másodperc 30,000 tokenenként. | Az első üzenetet teljes egészében beolvassa, körülbelül 29 másodperc 30,000 tokenenként. | Az első üzenetet teljes egészében beolvassa: 30,000 token 1.3-1.5 másodpercet vesz igénybe a munkaállomáson és 8-10 másodpercet a 8 GB-os laptopon. | Az első üzenetet teljes egészében beolvassa: 30,000 token körülbelül 2.3 másodpercet vesz igénybe a munkaállomáson és 15-22 másodpercet a 8 GB-os laptopon. | Az első üzenetet teljes egészében beolvassa: 30,000 token körülbelül 6 másodpercet vesz igénybe a munkaállomáson Q2_K-val és körülbelül 40 másodpercet a 8 GB-os laptopon. | Az első üzenetet teljes egészében beolvassa: 30,000 token 4-5 másodpercet vesz igénybe a munkaállomáson és 14-27 másodpercet a 8 GB-os laptopon. |

Továbbiak: [hol tárolódnak a dolgok](docs/INSTALL.md#where-things-are-stored), [az API](docs/DETAILS.md#using-it).

### Opcionális: nagyobb sebesség egy kártyán, ha az egész modell elfér a RAM-ban

Két választható beállítás (RubenTorneytól, #1904 és #1905). Akkor segítenek, ha egy grafikus kártyát használsz, és a RAM-od
minden szakértőt befogad (a PolyStrata aréna módja, például Q2_0 vagy IQ3_XXS egy 64 GB-os PC-n). Nyisd meg a konfigurációdat,
a `strata-<model>.json` fájlt a PolyStrata `terminal` mappájában ([hol](docs/INSTALL.md#where-things-are-stored)), és add hozzá:

- **Gyorsabb dekódolás:** `"--adapt-async", "1"` az `"args"` listához. A szakértői gyorsítótár ekkor egy segédszálon frissül
  ahelyett, hogy szüneteltetné a választ. RTX 5070-en mérve (Windows, Q2_0): +4-5% dekódolás, +7-10% kódon és hosszú
  dokumentumokon. A válaszok kissé eltérhetnek az alapértelmezettől (futásról futásra ugyanazok maradnak).
- **Gyorsabb promptbeolvasás Windowson:** `"STRATA_PIN_BY_NEED": "1"` az `"env"` blokkban. A Windows a RAM-nak csak körülbelül a
  felét tudja zárolni a grafikus kártya számára; ez először azokat a szakértőket zárolja, amelyekre a kártyának ténylegesen szüksége van. Az RTX 5070-en mérve:
  +4.4% promptbeolvasás.

```json
"args": [ ..., "--adapt-async", "1" ],
"env": { "STRATA_PIN_BY_NEED": "1" }
```

Indítsd újra a PolyStratát (`START-HERE.bat` vagy `./setup.sh`) a változtatás után. A visszavonáshoz távolítsd el a két bejegyzést.

## Valami rosszul ment?

- **A PC-m lefagyott, amikor a PolyStrata először elindult.** Ez normális, amíg betölti a modellt. Várj, és ne zárd be az
  ablakot. 10 perc után is lefagyva van? Indítsd újra a PC-t, zárd be a többi programot, és próbáld újra, vagy válassz kisebb méretet.
- **Leállt letöltés vagy telepítés közben.** Futtasd újra a `START-HERE.bat` fájlt (vagy a `./setup.sh` szkriptet). Onnan folytatja, ahol
  abbahagyta.
- **Nagyon lassú, és a lemezjelző lámpa folyamatosan villog, vagy azt írja, hogy "the engine stopped unexpectedly".** A PC-den
  nincs elég szabad RAM. Zárd be a többi programot (a böngészők sokat használnak), vagy válassz kisebb méretet (Q2_0 vagy IQ2_XS).
- **Azt írja, hogy a 8080-as port már használatban van.** A PolyStrata már fut. Keresd meg az ablakát.

További problémák és megoldásaik: [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md). Még mindig elakadtál? Nyiss egy
[issue-t](https://github.com/simplexai-labs/PolyStrata/issues), és csatold a `strata-<model>.log` fájlt a `terminal` mappából. Biztonsági problémát találtál? Jelentsd privátban: [SECURITY.md](SECURITY.md).

## Hogyan működik?

Az ilyen modellek általában több száz gigabájt grafikus memóriával rendelkező szervereken futnak. A grafikus kártyádnak
8-32 GB-ja van. A PolyStrata úgy teszi befogadhatóvá a modellt, hogy **megosztja a munkát az egész PC-den**. Gondolj egy konyhára: a dolgok, amelyeket
állandóan használsz, a pulton maradnak, a többi pedig a kamrában vár.

Minden modell ábrája és működése: [docs/HOW_IT_WORKS_MODELS.md](docs/HOW_IT_WORKS_MODELS.md).

## A PolyStratára építve

<p align="center"><a href="https://github.com/simplexai-labs/linger"><img src="https://raw.githubusercontent.com/simplexai-labs/linger/main/assets/linger-story.webp" width="820" alt="A Linger 28 másodpercben: egy laptop kinyílik, beállít egy helyi modellt, és alkalmazásokat csatlakoztat. A levelek, csevegések és megbeszélések megosztott memóriává válnak. Egy kérés ügynökcsapatot állít össze; egy ügynök használja a böngészőt, és jóváhagyásra vár, mielőtt e-mailt küldene. Egy időszerű emlékeztető naptárfoglaláshoz vezet, majd a laptop becsukódik."></a><br>
<sub>A Linger 28 másodpercben: beállít egy helyi modellt, csatlakoztatja az alkalmazásaidat, a leveleket és megbeszéléseket memóriává alakítja, és megkérdez, mielőtt e-mailt küldene.</sub></p>

A **[Linger](https://github.com/simplexai-labs/linger)** egy nyílt forráskódú személyes ügynök, amely teljes egészében a PC-den fut,
helyi modelljeivel a PolyStratán. Megtalálja, amire szükséged van az alkalmazásaidban, megjegyzi, ami fontos, és elintézi a dolgokat, amíg távol vagy. [Dokumentáció](https://docs.heylinger.com/) · [GitHub](https://github.com/simplexai-labs/linger)

Építettél valamit a PolyStratára? Nyiss egy [issue-t](https://github.com/simplexai-labs/PolyStrata/issues), és hozzáadjuk ide.

## Köszönetnyilvánítás és licenc

A Qwen3.8-Flash-Next a [Qwen csapattól](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) származik. Tömörítette az
[ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF), az UkisAI (Swift 1.5) és az Unsloth.
A GLM 5.3 Flash a
[neuralll](https://huggingface.co/neuralll/GLM-5.3-Flash-GSQ-RCO-3.0bit-Q4Kattn-GGUF), az Unsloth és patrickbdevaney fájljaiból fut.
A Qwen3.6-35B-A3B a Qwen csapattól, a Gemma 4 a Google-től és a DeepSeek V4 Flash a DeepSeektől származik, mindhárom az
[Unsloth](https://huggingface.co/unsloth) kvantálásában. Az LFM2.5-24B-A2B a
[Liquid AI-tól](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B) származik, az Unsloth kvantálásában és a Liquid AI saját
QAD-Q4_0 változatában. A Flint 40B-A2.5B a [Recursive-tól](https://huggingface.co/RecursiveSI/flint) származik, az Unsloth kvantálásában.
Az Inkling 2 Mini a [Thinking Machines-től](https://huggingface.co/thinkingmachines/Inkling-2-Mini) származik, az Unsloth
kvantálásában. A Groot 19B-A3B 261023 a GrootTeamtől származik, a [bartowski](https://huggingface.co/bartowski/GrootTeam_Groot-19B-A3B-261023-GGUF) kvantálásában.
A Kolibri 1 az [Aleph Alpha-tól](https://huggingface.co/Aleph-Alpha/Kolibri-1) származik, a
[Hob-forge](https://huggingface.co/Hob-forge/Kolibri-1-GGUF) GGUF-konverziójában.
A Clover-35B-A3B-Preview a [DiffuSpace-től](https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview) származik, a
[maternion](https://huggingface.co/maternion/Clover-35B-A3B-Preview-GGUF) kvantálásában és IsValorum APEX változatában.
Az Ornith 1.5 az ornith-ai-tól származik, a
[mudler](https://huggingface.co/mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF) APEX kvantálásában. A Tiel Coder 35B-A3B az Ornith 1.5 a
[peculiar-ragdoll](https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF-MTP) kvantálásában;
[u/Sensitive_Song4219](https://www.reddit.com/r/LocalLLM/comments/1x22inc/comment/pf3r111/) fedezte fel, hogy fut a PolyStratán.
A MiniCPM-V 4.7 35B-A3B az [OpenBMB-től](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-gguf) származik, saját
kvantálásukban; [iMilnb](https://github.com/iMilnb) hozta el a PolyStratára.
A PolyStrata a Niko1221 és közreműködői által készített
[Stratára](https://github.com/Niko1221/Strata) épül, és a
[llama.cpp / ggml](https://github.com/ggml-org/llama.cpp) részeit használja. Minden köszönetnyilvánítás:
[docs/HOW_IT_WORKS.md](docs/HOW_IT_WORKS.md#credits). A PolyStrata nyílt forráskódú az [MIT licenc](LICENSE) alatt. Néhány
résznek és minden modellnek saját licence van ([melyeknek](docs/HOW_IT_WORKS.md#license)).
