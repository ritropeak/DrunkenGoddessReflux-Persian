# فارسی‌ساز Drunken Goddess Reflux — «الهه مست»

ترجمهٔ فارسی خودمونی (محاوره‌ای) کامل بازی **Drunken Goddess Reflux** (Steam AppID 4150720)، همراه با فونت فارسی و نام فارسی بازی. نسخهٔ **۱.۰**.

## دانلود و نصب

از [ریلیز v1.0](https://github.com/ritropeak/DrunkenGoddessReflux-Persian/releases/tag/v1.0) فایل `DrunkenGoddessReflux-Persian.zip` را بردارید.

1. بازی را ببندید.
2. زیپ را باز کنید و روی `Install.bat` دوبار کلیک کنید.
3. در بازی: Settings > Language > «فارسی» (گزینهٔ دوم، بعد از English) > Confirm.

حذف: دوبار کلیک روی `Uninstall.bat`.
مود عربی (`zzzAR_P.*`) یا مود اوکراینی باید قبلش نصب نباشد.

## داخل بسته

- `zzzFA_P.pak / .utoc / .ucas` — مود: `DefaultGame.ini` با زبان `fa`، ۷ جایگاه فونت با وزیرمتن (Vazirmatn-DGR)، ۱۷ جدول متن.
- `Install.bat` / `Uninstall.bat` / `installer.ps1` — نصب‌کننده (بازی را در کتابخانه‌های استیم پیدا می‌کند یا پوشه را می‌پرسد).
- `README-FA.txt` — راهنمای نصب.

## محتوا

- **۱۴۴۸ کلید** ترجمهٔ فارسی در `translations/fa.csv`؛ از این تعداد ۱۴۴۵ کلید در ۱۷ جدول نسخهٔ ۱.۰.۰ بازی اعمال شده‌اند (۳ کلید `SYS_05BTN_SET_ADD_*` در جداول این نسخه وجود ندارد).
- نام بازی در متن‌ها `SYS_WINDOW_TITLE_010/020` شد «الهه مست»؛ ستون `en` و لوگوی بازی دست‌نخورده.
- فارسی محاوره‌ای، بدون نیم‌فاصله (ZWNJ)، با `{0}` و تگ‌های `[Straight]` / `[Strong]` دست‌نخورده.
- فونت: Vazirmatn-DGR (وزیرمتن Regular + گلیف‌های قرضی از DejaVu) در هر ۷ جایگاه `.ufont`.

| جدول | تعداد کلید |
|---|---:|
| Battle | 235 |
| BarTalk | 200 |
| Event | 200 |
| UI | 170 |
| Bar_Souls | 162 |
| SoulsSkill | 108 |
| Trick | 72 |
| Trophy | 70 |
| FamRule | 38 |
| Item | 38 |
| Bar_Femme | 36 |
| System | 33 |
| Past | 26 |
| EndingCall | 26 |
| Help | 14 |
| Drink | 12 |
| DEMO | 5 |

جمع: ۱۴۴۵ کلید در جداول. متن ورودی بازی از مود اوکراینی برداشته شده (۱۶ زبان در هر ورودی).

## ساختار ریپو

```
translations/fa.csv      ترجمه فارسی: key,en,fa
docs/                    ساخت مود، فونت، واژه‌نامه و وضعیت
src/                     توضیح داده منبع
tools/                   اسکریپت ساخت بسته (build_fa_package.py و ...)
```

- `docs/BUILD-MOD-FA.md` — روش ساخت و sha256 خروجی‌ها
- `docs/FONT-FA.md` — جزئیات فونت و نام بازی
- `docs/STATUS-FA.md` — وضعیت کار و چیزهای تست‌نشده
- `docs/GLOSSARY-FA.md` — واژه‌نامه اسم مشروب‌ها و اصطلاح‌ها

## تأیید شده / تأیید نشده

تأییدشده (اسکریپت): ۱۴۴۵/۱۴۴۵ کلید ستون ۱۵ فارسی، کد زبان `fa`، ۱۵ ستون دیگر بایت‌به‌بایت برابر مود عربی، ستون fa بدون ZWNJ، ۷ فونت 123472 بایت (`4 + 123468`) برابر وزیرمتن، pak سالم با ۸ ورودی.

تأیید نشده (نیاز به اجرای بازی): بارگذاری در `Content\Paks`، شکل‌دهی و راست‌به‌چپ (RTL) در ویجت‌ها، ظاهر وزیرمتن در UI. چون هر ۷ جایگاه فونت یک وزن (Regular) است، تیترها وزن جدا ندارند و نام زبان‌های CJK/تایلندی در فهرست زبان ممکن است مربع شوند.

## اعتبار

- بازی و متن اصلی: Alliance Arts Inc.
- استخراج رشته‌ها و ساختار جدول‌ها: [مود اوکراینی Drunken Goddess Reflux](https://github.com/demiurge868-wq/Ukrainizator-Drunken-Goddess-Reflux) — مبنای ۱۷ جدول متن.
- ساختار کانتینر و ایدهٔ جای فونت‌ها: مود عربی بازی (`zzzAR_P`).
- ترجمهٔ فارسی و بستهٔ نهایی: ritropeak.
