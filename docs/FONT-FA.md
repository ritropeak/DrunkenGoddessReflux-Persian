# فونت فارسی Drunken Goddess Reflux (AppID 4150720) — گزارش و نسخه ۲

آپدیت: ۲۵ دسامبر ۲۰۲۶

## خلاصه

مود فارسی حالا دو بخش دارد:

- `PersianTranslation_P.pak/.utoc/.ucas` — متن فارسی (ستون `uk` در هر ۱۷ uasset) + `DefaultGame.ini` (دست‌نخورده از مود اوکراینی؛ CultureName=`uk` و نام نمایشی «فارسی»). این سه فایل نسبت به نسخه قبل هیچ تغییری نکرده‌اند.
- `PersianFonts_P.pak` — هر ۷ فونت بازی (`.ufont`) که از مود عربی برداشته شده‌اند، با همان مسیرهای مجازی و mount `../../../`. بدون ini.

نتیجه: متن و فونت با هم نصب می‌شوند و دیگر مربع/حرف خالی نباید ببینیم (تأیید نهایی فقط با اجرای بازی).

## مود عربی چه چیزی را ثابت کرد

فایل `zzzAR_P.pak` (۳۴٬۳۹۱٬۱۷۷ بایت) با پارسر خودمان باز شد: pak نسخه ۱۱، چندورودی، بدون فشرده‌سازی/رمزنگاری، ۸ ورودی:

1. `PUKEY_GODDESS_SHOT_TRICK/Config/DefaultGame.ini`
2. تا ۸. هفت فونت:
   - `PUKEY_GODDESS_SHOT_TRICK/Content/Bacchus/Gameplay/Font/Amarante-Regular/Amarante-Regular.ufont`
   - `.../Font/MiSans-Demibold/MiSans-Demibold.ufont`
   - `.../Font/MiSans/MiSans-Normal.ufont`
   - `.../Font/MinSans-SemiBold/MinSans-SemiBold.ufont`
   - `.../Font/NotoSerif/NotoSerif-Black.ufont`
   - `.../Font/Oswald-Medium/Oswald-Medium.ufont`
   - `.../Font/ShipporiAntiqueB1/ShipporiAntiqueB1-Regular.ufont`

ساختار دقیق (تأییدشده با پارس و بازسازی):

- هر ورودی: هدر محلی ۵۳ بایتی (`off=0, size, unc=size, method=0, sha1(data), flags=0, blockSize=0`) + داده خام، پشت سر هم.
- جدول encoded entries: برای هر فایل ۱۲ بایت (`flags=0xE0000000`, offset هدر محلی, size).
- Directory index کامل: ۱۴ مسیر (از `/` تا پوشه هر فونت)، هر فایل با location = شماره ورودی × ۱۲.
- Primary index: mount=`../../../`, NumEntries=8, seed=0، و در این فایل Path-Hash Index هم دارد (`bHasPathHashIndex=1`, ۱۰۴ بایت).
- footer ۲۲۱ بایتی FPakInfo (نسخه ۱۱) مثل قبل.

چیزهایی که این مود ثابت کرد:

- **مسیر فونت‌ها:** بازی فونت‌ها را از همین ۷ مسیر `.../Content/Bacchus/Gameplay/Font/<نام>/<نام>.ufont` می‌خواند و جایگزینی‌شان با یک pak جدا کافی است. نیازی به asset یا ویرایش uasset نیست.
- **قالب `.ufont`:** هر فایل = ۴ بایت طول + یک فونت TTF/OTF استاندارد (sfnt از آفست ۴). یعنی فونت‌ها فایل خام UFS هستند، نه uasset.
- **پوشش حروف فارسی:** cmap هر ۷ فونت حروف `پ چ ژ گ ک ی` را دارد (و در GSUB هر ۷ تا اسکریپت `arab` هست). یعنی مود عربی فقط فونت‌های عربی‌دار را در همان مسیرها گذاشته و ظاهراً از فونت عریض‌تر (مثل Noto Arabic) گلیف‌ها را به همه اضافه کرده‌اند. هنوز شکل‌دهی/راست‌به‌چپ داخل بازی تست نشده.
- **ini عربی:** `SupportedLanguages` یک ورودی `CultureName="ar-MA"` با `SYS_05BTN_LNG_150` اضافه کرده بود. این نشان می‌دهد افزودن زبان جدید از طریق ini همان‌طور که حدس زده بودیم ممکن است؛ ولی ما مثل مود اوکراینی روی همان ستون `uk` ماندیم تا مسیر تست‌شده عوض نشود.

## آنچه ما می‌فرستیم

`PersianMod/PersianFonts_P.pak` (۳۴٬۳۳۷٬۸۸۶ بایت، ۷ ورودی، mount `../../../`، بدون ini) که فقط همان ۷ فونت است؛ هر ورودی بایت‌به‌بایت برابر فایل استخراج‌شده از مود عربی است:

| فونت | حجم (بایت) | sha256 (کوتاه) |
|---|---:|---|
| Amarante-Regular | 173,620 | f37a8296ea6f6963 |
| MiSans-Demibold | 7,695,440 | cb643c4b7bba7cf7 |
| MiSans-Normal | 7,582,196 | 4a32d27db8f00170 |
| MinSans-SemiBold | 5,409,824 | f8f3f48f00679ecc |
| NotoSerif-Black | 504,600 | 83606925c94bce44 |
| Oswald-Medium | 113,008 | ee1215ab9a5cf582 |
| ShipporiAntiqueB1-Regular | 12,857,416 | 6043f14dc6ef6489 |

(Hashes کامل در خروجی `tools/build_fonts_pak.py`.)

ابزارها:

- `tools/pakbuild.py` — حالا multi-entry هم می‌خواند و هم می‌سازد (پارس path-hash index هم پشتیبانی می‌شود)، به‌علاوه `read_pak_files` با بررسی sha1 هر ورودی. تست‌ها: pak اوکراینی هنوز بایت‌به‌بایت بازسازی می‌شود؛ pak عربی کامل پارس و round-trip شد؛ خروجی ما ۱۴۰ بایت کوچک‌تر از عربی است چون path-hash index ندارد (بقیه بایت‌ها ساختاراً یکسان).
- `tools/build_fonts_pak.py` — از روی `zzzAR_P.pak` همان ۷ فونت را برمی‌دارد، pak را می‌سازد، و خودش re-parse و مقایسه sha256 را انجام می‌دهد.

نصب: `installer.ps1` حالا چهار فایل (`PersianTranslation_P.pak/.utoc/.ucas` + `PersianFonts_P.pak`) را کپی می‌کند و Uninstall هر دو را پاک می‌کند. zip به‌روز شد: `DrunkenGoddessReflux-Persian.zip` (۲۰٬۰۷۹٬۶۹۴ بایت).

## تأییدشده (با اسکریپت)

- پارس دوباره `PersianFonts_P.pak`: ۷ مسیر درست، همه sha1 و sha256 با منبع برابر.
- `PersianTranslation_P.*` دست‌نخورده: ۱۸ چانک، ۱۷ uasset، ۱۴۴۸ کلید، ستون ۱۵ = ترجمه فارسی، `DefaultGame.ini` با `CultureName="uk"` سالم.
- ساختار pak خروجی از نظر ترتیب جداول با خروجی UnrealPak (مود عربی) یکی است جز نبودن path-hash index.

## تأیید نشده (نیاز به اجرای بازی)

- بارگذاری هر دو pak با هم در `~mods` (اولویت نام‌ها بین `PersianFonts_P` و `PersianTranslation_P` نباید تداخل داشته باشد چون مسیرها جداست).
- شکل‌دهی فارسی و راست‌به‌چپ در ویجت‌های بازی (چون CultureName هنوز `uk` است؛ اگر متن درست شکل گرفت ولی چپ‌چین ماند، باید سراغ CultureName=`fa` رفت).
- خوانا بودن فونت‌ها در اندازه‌های UI (همان ۷ فونت قبلی‌اند و متریک اصلی‌شان عوض نشده، فقط گلیف اضافه شده).

## نامعلوم‌ها

- آیا مود عربی گلیف‌های فارسی را با شکل درست (joining) داشته یا فقط کپی ساده cmap است؛ تست داخل بازی مشخص می‌کند.
- رفتار RTL در منو/دیالوگ.
