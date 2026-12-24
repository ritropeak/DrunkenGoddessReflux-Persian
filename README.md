# فارسی‌ساز Drunken Goddess Reflux

ترجمه فارسی خودمونی (محاوره‌ای) برای بازی **Drunken Goddess Reflux** (Steam AppID 4150720).

این ریپو فقط متن ترجمه و داده منبع رو نگه می‌داره؛ پکیج نهایی مود (uasset/utoc/ucas) جدا ساخته می‌شه.

## منبع رشته‌ها

متن بازی از مود فن‌مید‌شده اوکراینی استخراج شده:

- [demiurge868-wq/Ukrainizator-Drunken-Goddess-Reflux](https://github.com/demiurge868-wq/Ukrainizator-Drunken-Goddess-Reflux) — ساختار جدول‌ها و روش جایگزینی زبان رو از همین مود یاد گرفتیم.

جمع کل متن بازی: **۱۴۴۸ کلید** در ۱۷ جدول. هر کلید در ۱۶ زبان ذخیره شده و متن انگلیسی و ژاپنی اصلی هم داخل موده.

| جدول | تعداد کلید | وضعیت فارسی |
|---|---|---|
| Battle | 235 | — |
| BarTalk | 200 | — |
| Event | 200 | — |
| UI | 173 | ✅ دسته اول |
| Bar_Souls | 162 | — |
| SoulsSkill | 108 | — |
| Trick | 72 | — |
| Trophy | 70 | ✅ دسته اول |
| FamRule | 38 | — |
| Item | 38 | ✅ دسته اول |
| Bar_Femme | 36 | — |
| System | 33 | ✅ دسته اول |
| Past | 26 | — |
| EndingCall | 26 | — |
| Help | 14 | ✅ دسته اول |
| Drink | 12 | — |
| DEMO | 5 | — |

## ساختار ریپو

```
src/                 داده منبع و توضیح ساختارش
translations/fa.csv  ترجمه فارسی: key,en,fa
docs/                واژه‌نامه و وضعیت کار
```

- `translations/fa.csv` — هر سطر: کلید، متن انگلیسی، ترجمه فارسی. جایگزین‌های `{0}` و تگ‌های `[Straight]` / `[Strong]` دست‌نخورده می‌مونن.
- فارسی محاوره‌ای (خودمونی)، بدون نیم‌فاصله.
- واژه‌نامه اسم مشروب‌ها و اصطلاح‌ها: [docs/GLOSSARY-FA.md](docs/GLOSSARY-FA.md)

## وضعیت

- دسته اول: جدول‌های UI, Help, System, Item, Trophy — **۳۲۸ کلید ترجمه شد**.
- مانده: ۱۱۲۰ کلید (Battle, BarTalk, Event, Bar_Souls, SoulsSkill, Trick, FamRule, Bar_Femme, Past, EndingCall, Drink, DEMO).

## ریسک شناخته‌شده

فونت و ویجت‌های بازی باید گلیف فارسی و راست‌به‌چپ رو ساپورت کنن. اگه نکنن، باید فونت (مثل Vazirmatn) به پکیج اضافه یا جایگزین بشه. این فقط روی خود بازی قابل تست است.

## اعتبار

- بازی و متن اصلی: Alliance Arts Inc.
- ساختار مود و روش استخراج/جایگزینی زبان: مود اوکراینی بالا
- ترجمه فارسی: این ریپو
