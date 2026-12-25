# فونت فارسی و نام بازی — Drunken Goddess Reflux (AppID 4150720)

آپدیت: ۲۵ دسامبر ۲۰۲۶ (نسخهٔ ۱.۱، zzzFA_P)

## فونت‌ها

- هر ۷ جایگاه `.ufont` داخل `zzzFA_P.pak` از `fonts/Vazirmatn-DGR.ttf` ساخته شده‌اند (جای فونت‌های مود عربی). مسیر و نام ۷ ورودی مثل قبل است: Amarante-Regular, MiSans-Demibold, MiSans-Normal, MinSans-SemiBold, NotoSerif-Black, Oswald-Medium, ShipporiAntiqueB1-Regular.
- قالب `.ufont`: ۴ بایت طول (uint32 little-endian، بدون خودش) + بایت خام TTF/OTF. این قالب روی هر ۷ فونت مود عربی بررسی شد (عدد ۴ بایت اول برابر len(file)-4 و ماجیک TTF). طول وزیرمتن ۱۲۳٬۴۶۸ بایت است، پس هر `.ufont` دقیقاً ۱۲۳٬۴۷۲ بایت است.
- Vazirmatn-DGR = Vazirmatn Regular + گلیف‌های قرضی از DejaVu: ■ █ ●، Ⅰ–Ⅴ، Русский (`tools/merge_font.py`).
- پوشش: ASCII کامل ۳۲..۱۲۶ (لاتین، ارقام، نقطه‌گذاری)، ارقام فارسی/عربی، حروف فارسی (پ چ ژ گ ک ی ة)، نقطه‌گذاری فارسی، GSUB عربی با init/medi/fina/isol/rlig/calt/liga. رندر آزمایشی PIL با raqm درست بود.
- لاتین در وزیرمتن خوانا و سالم است؛ کمی عریض‌تر/هندسی‌تر از فونت اصلی بازی. متن‌هایی مثل QWERTY، 30FPS، Ver.1.0.0 و ©Alliance Arts Inc. مشکلی ندارند.
- کمبودها: CJK، تایلندی و سیریلیک کامل اوکراینی ندارد؛ چون جای هر ۷ فونت عوض شده، نام زبان‌های 日本語/简体中文/繁體中文/한국어/ไทย در فهرست زبان ممکن است مربع شوند. همچنین هر ۷ جایگاه وزن Regular (۴۰۰) است، پس تمایز وزن/سریف تیترها کم می‌شود.

## نام بازی

- در `translations/fa.csv` دو کلید `SYS_WINDOW_TITLE_010` و `SYS_WINDOW_TITLE_020` در ستون `fa` شدند «الهه مست».
- ستون `en` و ستون‌های ۰..۱۴ جداول دست‌نخورده‌اند (ستون ۰ جدول‌ها PUKEY GODDESS SHOT TRICK است). لوگوی بازی دست‌نخورده. هیچ نام انگلیسی بازی در ستون fa نمانده (۰ مورد).

## خروجی‌های نهایی (sha256)

| فایل | حجم (بایت) | sha256 |
|---|---:|---|
| `PersianMod/zzzFA_P.pak` | 919,375 | `5849668287ab37117ace34c727fb5260e761b5542ceaaff0576b075bf7624e16` |
| `PersianMod/zzzFA_P.utoc` | 2,519 | `20886b6cca1158d1569314993ff73506e1e2af4049c147470de67906934dfd89` |
| `PersianMod/zzzFA_P.ucas` | 1,852,968 | `0f647cefc48e917451e7e90ff3eb0b49c8ec084cfb4ed3cac09205b13905f4ad` |
| `DrunkenGoddessReflux-Persian.zip` | 1,056,154 | `b268760242aa5675dc3006655f47ee64d4d9dd9428862058ebf68104feae7d8b` |
| `fonts/Vazirmatn-DGR.ttf` | 123,468 | `f726d628f84cc8a58f569290b762f4e18e7038444ecc7b86383b5685410d134c` |

pak: ۸ ورودی (ini + ۷ فونت)، hasy=1، mount ../../../، Path-Hash Index مود عربی دوباره استفاده شد. هر ۷ فونت 123472 بایت و بایت خام‌شان برابر Vazirmatn-DGR.ttf است.

## تأییدشده (اسکریپت)

- کانتینر: ۱۸ چانک، ۱۷ uasset سالم، کد زبان ستون ۱۵ = fa، ۱۴۴۵/۱۴۴۵ کلید ستون ۱۵ فارسی؛ ۱۵ ستون دیگر بایت‌به‌بایت برابر مود عربی (جز SYS_05BTN_LNG_150 که هر ۱۶ ستون «فارسی» است).
- SYS_WINDOW_TITLE_010/020 ستون ۱۵ = «الهه مست»؛ ستون en دست‌نخورده؛ هیچ Drunken Goddess Reflux در ستون فارسی نمانده.
- ini فقط خط زبان با مود عربی فرق دارد (CultureName fa، SteamLanguage persian,english).

## تأیید نشده (نیاز به اجرای بازی)

- بارگذاری واقعی در Content\Paks و override شدن فونت‌ها/جداول توسط UE5.
- شکل‌دهی و راست‌به‌چپ (RTL) در ویجت‌ها و ظاهر وزیرمتن در UI.
- مربع شدن احتمالی نام زبان‌های CJK/تایلندی در فهرست زبان.
- اگر بازی آپدیت ۱.۰.۱ شد، جداول باید از نسخهٔ جدید ساخته شوند.
