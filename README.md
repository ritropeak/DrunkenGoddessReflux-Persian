# فارسی‌ساز Drunken Goddess Reflux

ترجمه فارسی خودمونی (محاوره‌ای) برای بازی **Drunken Goddess Reflux** (Steam AppID 4150720).

این ریپو فقظ متن ترجمه و داده‌های منبع رو نگه می‌داره؛ پکیج نهایی مود (uasset/utoc/ucas) بعدا ساخته می‌شه.

## منبع رشته‌ها

متن بازی از مود فن‌مید‌شده اوکراینی استخراج شده:

- [demiurge868-wq/Ukrainizator-Drunken-Goddess-Reflux](https://github.com/demiurge868-wq/Ukrainizator-Drunken-Goddess-Reflux) — دستش درد نکنه، ساختار جدول‌ها و همین روش جایگزینی زبان رو از همین مود یاد گرفتیم.

مود اوکراینی ۱۷ جدول `DA_LocalizeTextData_<Table>` رو داخل `UkrainianTranslation_P.ucas` جایگزین می‌کنه. هر کلید در ۱۶ زبان ذخیره شده: `ja, en, zh-hans, zh-hant, ko, fr, de, pl, ru, pt-br, es, es-419, it, tr, th, uk`.

جمع کل: **۱۴۴۸ کلید** در ۱۷ جدول.

| جدول | کليد | وضعیت فارسی |
|---|---|---|
| Battle | 235 | — |
| BarTalk | 200 | — |
| Event | 200 | — |
| UI | 173 | ✅ محوط اول |
| Bar_Souls | 162 | — |
| SoulsSkill | 108 | — |
| Trick | 72 | — |
| Trophy | 70 | ✅ محوط اول |
| FamRule | 38 | — |
| Item | 38 | ✅ محوط اول |
| Bar_Femme | 36 | — |
| System | 33 | ✅ محوط اول |
| Past | 26 | — |
| EndingCall | 26 | — |
| Help | 14 | ✅ محوط اول |
| Drink | 12 | — |
| DEMO | 5 | — |

## ساختار ریپو

```
src/                 داده منبع (متن انگلیسی اصلی + اوکراینی/ژاپنی به عنوان مرجع)
translations/fa.csv  ترجمه فارسی: key,en,fa
docs/                واژه‌نامه نام‌ها و وضعیت کار
```

- `translations/fa.csv` — هر سطر: کلید، متن انگلیسی، ترجمه فارسی. جایگزین‌های `{0}` و تگ‌های `[Straight]` / `[Strong]` دست‌نخورده می‌مونن.
- متن فارسی به فارسی محاوره‌ای (خودمونی، حرف روزمره) است، بدون نیم‌فاصله.

## وضعیت

- محوط اول: جدول‌های UI, Help, System, Item, Trophy — **۳۲۸ کلید ترجمه شد**.
- مانده: ۱۱۲۰ کلید در جدول‌های داستانی و بازی (Battle, BarTalk, Event, Bar_Souls, SoulsSkill, Trick, FamRule, Bar_Femme, Past, EndingCall, Drink, DEMO).

## ریسک شناخته‌شده

فونت و ویجت‌های بازی باید گلیف فارسی و راست‌به‌چپ رو ساپورت کنن. اگه نکنن، باید فونت (مثل Vazirmatn) به پکیج اضافه یا جایگزین بشه. این فقط روی خود بازی قابل تست است.

## اعتبار

- بازی و متن اصلی: Alliance Arts Inc.
- ساختار مود و روش استخراج/جایگزینی: مود اوکراینی بالا
- ترجمه فارسی: این ریپو
