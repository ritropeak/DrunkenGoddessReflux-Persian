# فونت فارسی و نام بازی — Drunken Goddess Reflux (AppID 4150720)

آپدیت: ۲۵ دسامبر ۲۰۲۶ (نسخهٔ ۱.۰، zzzFA_P)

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
| `PersianMod/zzzFA_P.utoc` | 2,519 | `a86f525ff20343b68ace2e08f74f606ecbc14850f5148f7bdbfa44e9ec1c3d81` |
| `PersianMod/zzzFA_P.ucas` | 1,853,170 | `57293071e393f1a9ee13ea64a2442300a385b1a1cd3634f3b0e29902ca3b1499` |
| `DrunkenGoddessReflux-Persian.zip` | 1,047,870 | `fc82622ea45920b2d6eb5616487aa3f92bd12432759b48c3c4f5c5f6c6243661` |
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
