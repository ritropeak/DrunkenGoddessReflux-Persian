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

تعداد کلید: **۱۴۴۸** (یکتا). طولانی‌ترین کلید ۳۴۳ کاراکتر (`SYS_ATTENTION_020`). تنها placeholderها: `{0}` (۳ بار)، `[Straight]`، `[Strong]`.

## فایل کامل CSV

فایل کامل `dgr_texts_en_uk_ja.csv` (۱.۴۴۸ سطر، ۵ ستون: `table,key,en,uk,ja`، حجم ۳۱۶KB) هنوز توی ریپو نیست؛ در کامیت بعدی همراه با محوط دوم اضافه می‌شه. الان فقط ستون `en` همان کلیدها داخل `translations/fa.csv` هست.

## قدم بعدی (ساخت مود)

1. اضافه کردن زبان `fa` به هر ۱۷ دیتا‌اسست (هم به آرایه زبان‌ها، هم یک رشته اضافه در هر ورودی) + کلید `SYS_05BTN_LNG_160` = «فارسی».
2. در `DefaultGame.ini` داخل pak: `+SupportedLanguages` برای `fa` با `SteamLanguage="persian"`.
3. بسته‌بندی مجدد با UnrealPak/zen/retoc مثل خود مود اوکراینی.
4. تست فونت و RTL روی خود بازی — ریسک اصلی همین‌جاست.
