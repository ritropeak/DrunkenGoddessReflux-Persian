# ساخت مود فارسی Drunken Goddess Reflux (AppID 4150720)

آپدیت: ۲۵ دسامبر ۲۰۲۶

## چه چیزی ساخته شد

مود آماده در `drunken-goddess-reflux/PersianMod/` (و zip: `DrunkenGoddessReflux-Persian.zip`):

- `PersianTranslation_P.utoc` (۲۵۱۹ بایت)
- `PersianTranslation_P.ucas` (۱٬۸۵۵٬۱۰۸ بایت)
- `PersianTranslation_P.pak` (۵۳٬۴۲۰ بایت — همان pak مود اوکراینی، دست‌نخورده)
- `Install.bat` / `Uninstall.bat` / `installer.ps1`

روش (Plan B): ساختار مود اوکراینی عیناً حفظ شد. هر ۱۷ فایل `DA_LocalizeTextData_*.uasset` داخل کانتینر IoStore باز شد، در هر ۱۴۴۸ کلید، ستون زبان اوکراینی (ایندکس ۱۵) با ترجمه فارسی جایگزین شد، و کلید `SYS_05BTN_LNG_150` در هر ۱۶ ستون «فارسی» شد. CultureName و SteamLanguage عوض نشد تا همان مسیری که مود اوکراینی کار می‌کند طی شود؛ فقط متن نمایشی منو «فارسی» است.

## نصب و تست (ویندوز)

1. بازی بسته باشد. مود اوکراینی اگر نصب است حذف شود.
2. `DrunkenGoddessReflux-Persian.zip` را باز کنید و `Install.bat` را بزنید. فایل‌ها در `...\PUKEY_GODDESS_SHOT_TRICK\PUKEY_GODDESS_SHOT_TRICK\Content\Paks\~mods` کپی می‌شوند.
3. بازی → Settings → Language → آخرین گزینه («فارسی») → Confirm.
4. تست: منو، دیالوگ بار، کارت‌ها/آیتم‌ها، Help، پایان دمو.

## تأییدشده و تأییدنشده

تأییدشده با اسکریپت روی همین فایل‌ها:
- هر ۱۷ uasset اصلی با پارسر ما دقیقاً بایت‌به‌بایت بازسازی می‌شود (سریالایزر FString درست است).
- بعد از جایگزینی: هر ۱۴۴۸ کلید ستون ۱۵ = ترجمه فارسی؛ ۱۵ ستون دیگر دست‌نخورده (جز SYS_05BTN_LNG_150 در هر ۱۶ ستون «فارسی»).
- CookedSerialSize هر export به‌روز شد؛ هدر جز همان چند بایت تغییر نکرد.
- کانتینر جدید دوباره با پارسر خوانده شد: ۱۸ چانک، ۳۸ بلوک بدون فشرده‌سازی، ۱۶ بایت align، SHA1 متای هر چانک درست، offset/length و directory index سالم.
- DefaultGame.ini داخل pak عوض نشد.

تأیید نشده (نیاز به بازی): بارگذاری توسط UE (پارسر مستقل ثالث مثل retoc/CUE4Parse اینجا اجرا نشد)؛ فونت فارسی و shaping/RTL.

## بازسازی

`python tools/build_persian_mod.py --mod-dir files --csv translations/fa.csv --out out`

`--mod-dir` پوشه فایل‌های مود اوکراینی (`UkrainianTranslation_P.utoc/.ucas/.pak`) است. خروجی سه فایل `PersianTranslation_P.*`.

## ریسک‌ها

1. فونت/RTL (اصلی‌ترین): اگر مربع یا جهت اشتباه شد باید فونت فارسی اضافه شود.
2. CultureName روی uk مانده؛ اگر بازی برای RTL به کد fa نگاه کند باید DefaultGame.ini با fa دوباره pack شود (UnrealPak/retoc).
3. آپدیت بازی ممکن است uassetها را عوض کند؛ باید از نسخه جدید ساخته شود.
