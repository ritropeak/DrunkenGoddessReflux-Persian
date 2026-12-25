# ساخت مود فارسی Drunken Goddess Reflux (AppID 4150720)

آپدیت: ۲۵ دسامبر ۲۰۲۶ (بستهٔ ۳ — `zzzFA_P`)

## خروجی نهایی

در `drunken-goddess-reflux/PersianMod/` و `DrunkenGoddessReflux-Persian.zip`:

- `zzzFA_P.pak` (۳۴٬۳۹۱٬۱۷۵ بایت) — `DefaultGame.ini` + ۷ فونت `.ufont`، mount `../../../`، pak v11 با Path-Hash Index
- `zzzFA_P.utoc` (۲٬۵۱۹) و `zzzFA_P.ucas` (۱٬۸۵۳٬۱۸۶) — ۱۷ جدول متن، ستون ۱۵ فارسی، کد زبان `fa`
- `Install.bat` / `Uninstall.bat` / `installer.ps1` / `README-FA.txt`

همه به `PUKEY_GODDESS_SHOT_TRICK\Content\Paks` کپی می‌شوند؛ نام‌ها با `zzz` شروع می‌شوند تا بعد از فایل اصلی بازی بارگذاری شوند (همان کاری که مود عربی می‌کند).

## روش بستهٔ ۳ (کپی ساختار مود عربی)

1. `zzzAR_P.pak/.utoc/.ucas` مود عربی باز شد:
   - `DefaultGame.ini` نسخهٔ ۱.۰.۰ با خط `CultureName="ar-MA"` (دومین زبان، بعد از English، با کلید نام `SYS_05BTN_LNG_150`).
   - ۱۷ جدول ۱۶‌ستونه با کد زبان ستون ۱۵ = `ar-ma` و متن عربی؛ ۱۴۴۵ کلید (نسخهٔ ۱.۰.۰).
   - ۷ فونت `.ufont` در همان pak، با Path-Hash Index.
2. جداول مبنا = همان ۱۷ جدول ۱.۰.۰ مود عربی (نسخهٔ بازی مالک `Ver.1.0.0` است). در هر فایل:
   - عضو ۱۵ آرایهٔ زبان‌ها → `fa`
   - ستون ۱۵ هر کلید → ستون `fa` از `translations/fa.csv`
   - `SYS_05BTN_LNG_150` در ستون ۱۶ → «فارسی»
   - ستون‌های ۰..۱۴ دست‌نخورده.
3. کانتینر جدید با قالب IoStore مود اوکراینی (۱۷ چانک + چانک هدر ۴۷۲ بایتی) ساخته شد؛ IDهای چانک‌ها مسیرمحور و یکسان‌اند.
4. `DefaultGame.ini`: همان ini مود عربی، فقط خط `ar-MA` به
   `+SupportedLanguages=(CultureName="fa",DisplayName=LOCTABLE("DA_LocalizeTextData_UI", "SYS_05BTN_LNG_150"),SteamLanguage="persian,english")`
   تغییر کرد.
5. `zzzFA_P.pak` با همان ۸ مسیر/ترتیب مود عربی ساخته شد و Path-Hash Index ۱۰۴ بایتی مود عربی (همان مسیرها) دوباره استفاده شد.
6. `WB_Title.uasset` مود عربی (ویجت صفحهٔ عنوان) کپی نشد.

## ساخت مجدد

ورودی‌ها: پوشهٔ مود عربی (`zzzAR_P.*`)، پوشهٔ فایل‌های مود اوکراینی (`UkrainianTranslation_P.utoc/.ucas`)، `translations/fa.csv`.

```
python tools/build_fa_package.py ^
  --ar-dir ar ^
  --ua-dir ua\files ^
  --csv translations\fa.csv ^
  --out-dir out
```

خروجی: `out/zzzFA_P.pak/.utoc/.ucas` (نام پایه با `--name` عوض می‌شود). اسکریپت همهٔ assertها را خودش انجام می‌دهد: کد زبان `fa`، پوشش ۱۴۴۵/۱۴۴۵، دست‌نخوردگی ۱۵ ستون دیگر، سالم بودن pak و کانتینر و فونت‌ها. (به `tools/build_persian_mod.py` برای توابع خواندن/ساخت uasset و کانتینر نیاز دارد.)

## تأیید شده / تأیید نشده

تأییدشده (اسکریپت):
- پارس دوبارهٔ کانتینر: ۱۸ چانک، ۱۷ uasset، هر ۱۴۴۵ کلید ستون ۱۵ = ترجمهٔ فارسی، `SYS_05BTN_LNG_150` همه «فارسی»؛ ۱۵ ستون دیگر بایت‌به‌بایت مثل مود عربی.
- بازسازی بایت‌به‌بایت uassetهای عربی قبل از تغییر.
- pak: ۸ ورودی، sha1 سالم، فونت‌ها بایت‌به‌بایت برابر منبع، `hasy=1`، mount `../../../`، ini فقط یک خط تفاوت با مود عربی.

تأیید نشده (بازی واقعی):
- بارگذاری فونت‌ها/متن‌ها و override شدن فایل‌های اصلی (علت شکست بستهٔ ۲ نام فایل قبل از `PUKEY...` بود؛ بستهٔ ۳ نام `zzzFA_P` و محل `Content\Paks` مود عربی را کپی می‌کند).
- شکل‌دهی/RTL فارسی.

## بسته‌های قبلی (تاریخی)

- بستهٔ ۱: `tools/build_persian_mod.py` از روی مود اوکراینی — ستون `uk` (index 15) با فارسی پر شد، `CultureName="uk"` دست‌نخورده، ini مود اوکراینی. خروجی `PersianTranslation_P.*`.
- بستهٔ ۲: `tools/build_fonts_pak.py` — همان ۷ فونت مود عربی را در یک pak جدا (`PersianFonts_P.pak`) گذاشت. در بازی فونت‌ها بارگذاری نشدند (علت: اولویت نام فایل).
- این دو فایل همچنان در `tools/` می‌مانند ولی برای ساخت نسخهٔ جدید استفاده نمی‌شوند.

## ریسک‌ها

- اگر بازی آپدیت شود و uassetهای متن عوض شوند، باید از نسخهٔ جدید دوباره ساخته شود.
- اگر مود عربی یا اوکراینی هم‌زمان نصب باشد، هر دو همان ۱۷ جدول و `DefaultGame.ini` را عوض می‌کنند؛ installer detects و جلوی نصب را می‌گیرد.
- اگر فونت‌های عربی در برخی صفحه‌ها (مثل Shippori برای عنوان‌ها) گلیف فارسی نداشته باشند، باید نسخهٔ فارسی‌شدهٔ همان فونت‌ها (مثل Vazirmatn مخلوط) در `.ufont` ساخته شود.
