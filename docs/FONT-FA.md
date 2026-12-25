# مود فارسی Drunken Goddess Reflux (AppID 4150720) — بستهٔ ۳ (zzzFA_P)

آپدیت: ۲۵ دسامبر ۲۰۲۶

## خلاصه

بستهٔ ۳ دقیقاً به شکل مود عربیِ کارکرده ساخته شد:

- `zzzFA_P.pak` — یک pak با `DefaultGame.ini` (زبان جدید `CultureName="fa"` با نام نمایشی «فارسی») + هر ۷ فونت `.ufont` بازی (همان فونت‌های مود عربی). mount `../../../`، pak نسخهٔ ۱۱، با Path-Hash Index.
- `zzzFA_P.utoc` / `zzzFA_P.ucas` — هر ۱۷ جدول `DA_LocalizeTextData_*.uasset`، ۱۶ ستون، ستون ۱۵ = ترجمهٔ فارسی، کد زبان جدول‌ها `fa` (جای `ar-ma` مود عربی / `uk` مود اوکراینی).
- نصب در `PUKEY_GODDESS_SHOT_TRICK\Content\Paks` (همان محل مود عربی)، با نام `zzz...` تا بعد از فایل‌های اصلی بازی بارگذاری شود.

## مود عربی چه می‌کند (تحلیل کامل)

فایل‌های مود عربی (`zzzAR_P.pak` ۳۴٬۳۹۱٬۱۷۷ بایت، `zzzAR_P.utoc` ۲٬۶۲۲، `zzzAR_P.ucas` ۱٬۹۳۱٬۲۴۶) باز و با مود اوکراینی/بازی مقایسه شدند:

- **ini:** مود عربی `DefaultGame.ini` نسخهٔ ۱.۰.۰ بازی را برداشته و در `[/Script/Bacchus.BCS_DeveloperSettings_UserSettings]` یک خط زبان جدید اضافه کرده، دومین ورودیِ لیست (بعد از English):
  `+SupportedLanguages=(CultureName="ar-MA",DisplayName=LOCTABLE("DA_LocalizeTextData_UI", "SYS_05BTN_LNG_150"),SteamLanguage="arabic,english")`
  خط `uk` مود اوکراینی را ندارد (چون از ini خود بازی ۱.۰.۰ شروع کرده). `ProjectVersion=1.0.0` و `DemoLabel=DEMO Ver. 1.0.0`.
- **جدول‌ها:** هر ۱۷ uasset همان ۱۶ ستون قبلی را دارند؛ فقط عضو پانزدهم آرایهٔ زبان‌ها از `uk` به `ar-ma` عوض شده و ستون ۱۵ پر از متن عربی است. تعداد کلیدها ۱۴۴۵ است (نسخهٔ ۱.۰.۰؛ سه کلید `SYS_05BTN_SET_ADD_000/010/020` که در ۱.۰.۱ اضافه شده‌اند در آن نیست). ستون‌های ۰ تا ۱۴ دست‌نخورده‌اند. `SYS_05BTN_LNG_150` در هر ۱۶ ستون «العربية» است.
- **فونت‌ها:** هر ۷ فونت `.ufont` (Amarante-Regular، MiSans-Demibold، MiSans-Normal، MinSans-SemiBold، NotoSerif-Black، Oswald-Medium، ShipporiAntiqueB1-Regular) در همان pak کنار ini هستند، در مسیرهای `PUKEY_GODDESS_SHOT_TRICK/Content/Bacchus/Gameplay/Font/<نام>/<نام>.ufont` با mount `../../../`. هر `.ufont` = ۴ بایت طول + TTF/OTF خام. cmap همه‌شان `پ چ ژ گ ک ی` دارد و GSUB با اسکریپت `arab`.
- **کانتینر:** `zzzAR_P.utoc/.ucas` شامل ۱۷ جدول + یک `WB_Title.uasset` بازپخت‌شده (ویجت صفحهٔ عنوان، بدون متن عربی داخلش؛ احتمالاً اصلاح چیدمان RTL) + یک چانک ۷۲۰ بایتی غیر‌asset در انتها است.
- **نحوهٔ نصب:** فایل‌ها مستقیم در `Content\Paks` (نه `~mods`) کپی می‌شوند؛ پیشوند `zzz` باعث می‌شود بعد از `PUKEY_GODDESS_SHOT_TRICK-Windows` بارگذاری شوند و نسخهٔ اصلی را override کنند.

## چرا بستهٔ ۲ کار نکرد

اسکرین‌شات تست بستهٔ ۲ نشان می‌داد «Ver.1.0.0» و «©Alliance Arts Inc.» با فونت اصلی رندر می‌شوند ولی متن‌های فارسی خالی‌اند؛ یعنی **فونت‌های جایگزین اصلاً بارگذاری نشده بودند**. فایل‌های ما با نام `PersianTranslation_P.*` / `PersianFonts_P.pak` شروع می‌شدند که در ترتیب الفبایی قبل از `PUKEY_GODDESS_SHOT_TRICK-Windows` می‌آیند؛ مودهای کارکرده (`UkrainianTranslation_P` و `zzzAR_P`) بعد از فایل اصلی بارگذاری می‌شوند. بستهٔ ۳ همان الگوی `zzz` + محل `Content\Paks` را دقیقاً تکرار می‌کند.

## آنچه ساخته شد (بستهٔ ۳)

| فایل | حجم (بایت) | sha256 |
|---|---:|---|
| `zzzFA_P.pak` | 34,391,175 | `a2db2c27546237863b90c58ca606bba4dbf1dbbe0621dee8ec608e6d38975180` |
| `zzzFA_P.utoc` | 2,519 | `fe4f604a4aa95ee1490a6d3b18761d63c4c893ed9796df4ceb92742c8116a4b1` |
| `zzzFA_P.ucas` | 1,853,186 | `46596a9cfc84dd3f20831661569a596d2fba406cc5e8b15efe130e9be1a7fd92` |

- **جدول‌ها:** از روی جداول ۱.۰.۰ خود مود عربی (همان نسخهٔ بازی مالک: `Ver.1.0.0`) ساخته شد: عضو ۱۵ آرایهٔ زبان‌ها `fa`، ستون ۱۵ ترجمهٔ فارسی از `translations/fa.csv` (۱۴۴۵/۱۴۴۵ کلید؛ سه کلید اضافهٔ ۱.۰.۱ در CSV بی‌استفاده ماند)، `SYS_05BTN_LNG_150` در هر ۱۶ ستون «فارسی»، بقیهٔ ۱۵ ستون بایت‌به‌بایت برابر مود عربی. کانتینر با قالب مود اوکراینی (۱۷ چانک + چانک هدر ۴۷۲ بایتی) بازسازی شد؛ IDها یکسان و directory index سالم.
- **ini:** همان ini ۱.۰.۰ مود عربی با فقط یک تغییر: خط `ar-MA` شد
  `+SupportedLanguages=(CultureName="fa",DisplayName=LOCTABLE("DA_LocalizeTextData_UI", "SYS_05BTN_LNG_150"),SteamLanguage="persian,english")`
- **فونت‌ها:** بایت‌به‌بایت همان ۷ فونت مود عربی (جدول sha در ادامه).
- **pak:** همان ۸ مسیر و همان ترتیب مود عربی (ini + ۷ فونت)؛ Path-Hash Index ۱۰۴ بایتی مود عربی (چون مسیرها و ترتیب یکی است) دوباره استفاده شد؛ `hasy=1`، mount `../../../`.
- **حذف‌شده:** `WB_Title.uasset` و چانک ۷۲۰ بایتی مود عربی کپی نشدند (متنی لازم نیست؛ ویجت صفحهٔ عنوان نسخهٔ ۱.۰.۰ را دست نمی‌زنیم).

### فونت‌ها (همان مود عربی)

| فونت | حجم (بایت) | sha256 (کوتاه) |
|---|---:|---|
| Amarante-Regular | 173,620 | f37a8296ea6f6963 |
| MiSans-Demibold | 7,695,440 | cb643c4b7bba7cf7 |
| MiSans-Normal | 7,582,196 | 4a32d27db8f00170 |
| MinSans-SemiBold | 5,409,824 | f8f3f48f00679ecc |
| NotoSerif-Black | 504,600 | 83606925c94bce44 |
| Oswald-Medium | 113,008 | ee1215ab9a5cf582 |
| ShipporiAntiqueB1-Regular | 12,857,416 | 6043f14dc6ef6489 |

## ابزارها

- `tools/pakbuild.py` — خواندن/ساخت multi-entry pak؛ حالا در `build_pak_multi` پارامتر `path_hash_index` هم دارد.
- `tools/build_fa_package.py` — سازندهٔ بستهٔ ۳ از روی `zzzAR_P.*` (جداول/ini/فونت/هش) + قالب کانتینر اوکراینی + `translations/fa.csv`.
- `tools/build_persian_mod.py` و `tools/build_fonts_pak.py` — بستهٔ ۱ و ۲ (تاریخی).

## نصب و زیپ

- `PersianMod/installer.ps1`: سه فایل `zzzFA_P.*` را در `Content\Paks` کپی می‌کند؛ فایل‌های نسخهٔ قبلی (`PersianTranslation_P.*`, `PersianFonts_P.pak`) را از هر دو محل پاک می‌کند؛ اگر `zzzAR_P.*` یا `UkrainianTranslation_P.*` پیدا کند هشدار می‌دهد و نصب نمی‌کند (هر دو همان جدول‌ها/ini را عوض می‌کنند).
- زیپ: `DrunkenGoddessReflux-Persian.zip` — ۲۰٬۱۵۱٬۹۵۲ بایت، sha256 `5bb08760c2c2654ea7798e856ac3020d4a3b1b6488f32a37073862a72bad7272`، ۷ فایل flat: `Install.bat`, `Uninstall.bat`, `installer.ps1`, `README-FA.txt`, `zzzFA_P.pak/.utoc/.ucas`.

## تأییدشده (با اسکریپت)

- خواندن و parse دوبارهٔ `zzzFA_P.utoc/.ucas`: ۱۸ چانک (۱۷ جدول + هدر)، ۱۷ uasset سالم، کد زبان ستون ۱۵ = `fa`، ۱۴۴۵/۱۴۴۵ کلید ستون ۱۵ = فارسی، ۱۵ ستون دیگر بایت‌به‌بایت برابر مود عربی (جز `SYS_05BTN_LNG_150` که هر ۱۶ ستون «فارسی» است).
- بازسازی بایت‌به‌بایت جداول عربی قبل از تغییر (round-trip پارسر).
- `zzzFA_P.pak`: ۸ ورودی، sha1 هر ورودی سالم، فونت‌ها بایت‌به‌بایت برابر منبع، `hasy=1`، mount `../../../`، ini فقط یک خط تفاوت با مود عربی دارد.
- `DefaultGame.ini` شامل `CultureName="fa"` و هیچ خط `uk` یا `ar-MA` نیست.

## تأیید نشده (نیاز به اجرای بازی)

- بارگذاری واقعی هر سه فایل در `Content\Paks` توسط UE ۵ و override شدن فونت‌های اصلی (علت شکست قبلی نام فایل بود؛ با `zzzFA_P` باید مثل `zzzAR_P` باشد).
- شکل‌دهی و راست‌به‌چپ فارسی در ویجت‌ها (CultureName اکنون `fa` است؛ UE این فرهنگ را RTL می‌شناسد).
- ظاهر فونت‌ها در اندازه‌های UI و اینکه فونت‌های عربی حروف فارسی را درست بچینند.
- اگر بازی آپدیت ۱.۰.۱ شد، جداول باید دوباره از همان نسخه ساخته شوند.
