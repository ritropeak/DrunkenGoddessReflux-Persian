# داده منبع — از کجا آمد

متن‌های بازی از مود فن‌مید‌شده اوکراینی برداشته شده:

- ریپو: https://github.com/demiurge868-wq/Ukrainizator-Drunken-Goddess-Reflux
- فایل‌های اصلی مود: `UkrainianTranslation_P.utoc` + `UkrainianTranslation_P.ucas` (UE5 IoStore، ۱۷ دیتا‌اسست) و `UkrainianTranslation_P.pak` (فقط `DefaultGame.ini`).

## ساختار دیتا

هر کلید در ۱۶ زبان ذخیره شده، با ترتیب ثابت:

```
ja, en, zh-hans, zh-hant, ko, fr, de, pl, ru, pt-br, es, es-419, it, tr, th, uk
```

یعنی متن انگلیسی و ژاپنی اصلی هم داخل مود هستند، نه فقط اوکراینی. رشته‌ها در قالب FString آنریل ذخیره شدن (منفی = UTF-16LE، مثبت = ASCII/UTF-8) و فشرده‌سازی ندارن، پس خواندن مستقیم بایتی کافیه.

## جدول‌ها

۱۷ جدول `DA_LocalizeTextData_<Table>`:

`Bar_Souls`، `Trick`، `Past`، `System`، `BarTalk`، `DEMO`، `EndingCall`، `SoulsSkill`، `UI`، `Help`، `FamRule`، `Item`، `Bar_Femme`، `Battle`، `Drink`، `Trophy`، `Event`

تعداد کلید: **۱۴۴۸** در `translations/fa.csv`؛ ۱۴۴۵ کلید در خود جداول نسخهٔ ۱.۰.۰ بازی. طولانی‌ترین کلید `SYS_ATTENTION_020`. تنها placeholderها: `{0}` (۳ بار)، `[Straight]`، `[Strong]`.

## فایل کامل CSV منبع

`src/dgr_texts_en_uk_ja.csv` (۱۴۴۸ سطر، ستون‌های `table,key,en,uk,ja`، حجم ۳۱۶KB) هنوز توی ریپو نیست. `translations/fa.csv` هر ۱۴۴۸ کلید را دارد (`key,en,fa`).

## ساخت مود

- جداول مبنا: ۱۷ جدول نسخهٔ ۱.۰.۰ مود عربی (`zzzAR_P`)، ستون ۱۵ با ترجمهٔ فارسی پر شد و کد زبانش `fa` شد.
- کانتینر: قالب IoStore مود اوکراینی (۱۷ چانک + هدر).
- `DefaultGame.ini`: خط `ar-MA` به `fa` با `SteamLanguage="persian,english"` تغییر کرد.
- فونت‌ها: هر ۷ جایگاه `.ufont` از `fonts/Vazirmatn-DGR.ttf` ساخته شد.
- جزئیات و دستور ساخت در `docs/BUILD-MOD-FA.md` و `docs/FONT-FA.md`.
