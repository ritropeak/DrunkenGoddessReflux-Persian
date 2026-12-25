# ساخت مود فارسی Drunken Goddess Reflux — الهه مست (AppID 4150720)

آپدیت: ۲۵ دسامبر ۲۰۲۶ (نسخهٔ ۱.۱ — zzzFA_P)

## خروجی نهایی

در `drunken-goddess-reflux/PersianMod/` و `DrunkenGoddessReflux-Persian.zip`:

- `zzzFA_P.pak` (۹۱۹٬۳۷۵ بایت) — DefaultGame.ini + ۷ فونت .ufont از Vazirmatn-DGR.ttf، mount ../../../، pak v11 با Path-Hash Index
- `zzzFA_P.utoc` (۲٬۵۱۹) و `zzzFA_P.ucas` (۱٬۸۵۲٬۹۶۸) — ۱۷ جدول متن، ستون ۱۵ فارسی، کد زبان fa
- Install.bat / Uninstall.bat / installer.ps1 / README-FA.txt
- زیپ: ۱٬۰۵۶٬۱۵۴ بایت، sha256 `b268760242aa5675dc3006655f47ee64d4d9dd9428862058ebf68104feae7d8b`

همه در `PUKEY_GODDESS_SHOT_TRICK\Content\Paks` کپی می‌شوند؛ نام‌ها با zzz شروع می‌شوند تا بعد از فایل اصلی بازی بارگذاری شوند.

## روش ساخت (نسخهٔ ۱.۰، پایه)

1. جداول مبنا همان ۱۷ جدول نسخهٔ ۱.۰.۰ مود عربی (zzzAR_P.*) هستند. ستون ۱۵ از translations/fa.csv؛ کد زبان ستون ۱۵ = fa؛ SYS_05BTN_LNG_150 در هر ۱۶ ستون «فارسی»؛ ستون‌های ۰..۱۴ دست‌نخورده.
2. کانتینر با قالب IoStore مود اوکراینی (۱۷ چانک + هدر) بازسازی شد.
3. DefaultGame.ini: خط ar-MA به `+SupportedLanguages=(CultureName="fa",DisplayName=LOCTABLE("DA_LocalizeTextData_UI", "SYS_05BTN_LNG_150"),SteamLanguage="persian,english")` تغییر کرد.
4. فونت‌ها: همان ۷ مسیر .ufont، محتوا از fonts/Vazirmatn-DGR.ttf با `struct.pack('<I', len(font)) + raw_ttf` ساخته شد (۱۲۳٬۴۷۲ بایت هر کدام).
5. نام بازی: SYS_WINDOW_TITLE_010/020 ستون fa = «الهه مست»؛ ستون en و لوگو دست‌نخورده.
6. zzzFA_P.pak با همان ۸ مسیر/ترتیب مود عربی و Path-Hash Index آن ساخته شد. WB_Title.uasset کپی نشد.

## ساخت مجدد

```
python tools/build_fa_package.py --ar-dir ar --ua-dir ua/files --csv translations/fa.csv --out-dir out --font fonts/Vazirmatn-DGR.ttf
```

بدون --font همان ۷ فونت مود عربی کپی می‌شوند. اسکریپت خودش assert می‌کند: کد زبان fa، پوشش ۱۴۴۵/۱۴۴۵، دست‌نخوردگی ۱۵ ستون دیگر، سالم بودن pak/کانتینر، و ۷/۷ بودن طول و بایت‌های .ufont.

### پچ متن روی بیلد موجود (نسخهٔ ۱.۱ به بعد)

برای پاس‌های ترجمه (مثل پاس «باحال‌تر» ۱.۱) لازم نیست مود عربی/اوکراینی دوباره دانلود شود؛ فقط ستون ۱۵ همان ۱۷ جدول از CSV نو می‌شود:

```
python tools/patch_fa_text.py --src-dir PersianMod --csv translations/fa.csv --out-dir out
```

خروجی: `out/zzzFA_P.utoc` و `out/zzzFA_P.ucas`؛ `zzzFA_P.pak` (ini + فونت‌ها) دست نمی‌خورد و همان قبلی کپی می‌شود. اسکریپت assert می‌کند: ۱۴۴۵/۱۴۴۵ کلید، ستون fa برابر CSV، ۱۵ ستون دیگر برابر بیلد مبنا، کد زبان fa، و بازسازی بایت‌به‌بایت یک uasset بدون تغییر. با CSV ۱.۰، همین اسکریپت بایت‌به‌بایت همان utoc/ucas ۱.۰ را می‌دهد.

## خروجی‌ها

| فایل | حجم (بایت) | sha256 |
|---|---:|---|
| zzzFA_P.pak | 919,375 | `5849668287ab37117ace34c727fb5260e761b5542ceaaff0576b075bf7624e16` |
| zzzFA_P.utoc | 2,519 | `20886b6cca1158d1569314993ff73506e1e2af4049c147470de67906934dfd89` |
| zzzFA_P.ucas | 1,852,968 | `0f647cefc48e917451e7e90ff3eb0b49c8ec084cfb4ed3cac09205b13905f4ad` |

## تأیید شده / تأیید نشده

تأییدشده (اسکریپت): کانتینر ۱۸ چانک/۱۷ uasset سالم؛ ۱۴۴۵ کلید ستون ۱۵ فارسی؛ ۱۵ ستون دیگر مثل مود عربی؛ pak ۸ ورودی با sha1 سالم؛ ۷ فونت 123472 = 4 + 123468 با بایت خام برابر وزیرمتن؛ hasy=1؛ mount ../../../.

تأیید نشده (بازی واقعی): بارگذاری و override فونت‌ها/متن‌ها؛ شکل‌دهی/RTL فارسی؛ ظاهر وزیرمتن؛ تیترها با وزن Regular و مربع شدن احتمالی نام زبان‌های CJK/تایلندی.

## بسته‌های قبلی

- بستهٔ ۱: tools/build_persian_mod.py از روی مود اوکراینی.
- بستهٔ ۲: tools/build_fonts_pak.py با ۷ فونت مود عربی جدا (بارگذاری نشد).
- بستهٔ ۳: zzzFA_P با فونت‌های مود عربی؛ متن‌ها فارسی شدند ولی فونت گلیف فارسی نداشت/خالی بود.
- بستهٔ ۴: همین ساختار با Vazirmatn-DGR در هر ۷ جایگاه و نام «الهه مست».
- نسخهٔ ۱.۰: همان ساختار، با دو اصلاح ترجمه (`SOULS_UNIQUE_LUST04_010` «دلبرم» → «عشقم»؛ `BAR_F_NEXTBATTLE_PHASE000_080` «دل هامون» → «قلبامون»)، مستندات تمیز و ریلیز گیت‌هاب.
- نسخهٔ ۱.۱: پاس «باحال‌تر» (۹۶ کلید در ۱۰ جدول) با `tools/patch_fa_text.py` روی همان کانتینر؛ pak دست‌نخورده؛ ریلیز v1.1.

## ریسک‌ها

- آپدیت بازی و عوض شدن uassetها → ساخت از نسخهٔ جدید.
- نصب هم‌زمان مود عربی/اوکراینی → installer جلوی نصب را می‌گیرد.
- در صورت ضعیف بودن تیترها، می‌شود بعداً وزن‌های Bold/Black وزیرمتن را برای جایگاه‌های تیتر گذاشت.
