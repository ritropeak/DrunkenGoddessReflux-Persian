# فونت فارسی Drunken Goddess Reflux (AppID 4150720) — گزارش و نقشه

اپدیت: ۲۵ دسامبر ۲۰۲۶

## خلاصه

مود فارسی کار می‌کند (گزینه زبان هست، متن‌ها عوض شده‌اند) ولی حروف خالی/«؟» می‌آیند، چون فونت‌های بازی گلیف عربی/فارسی ندارند. تنها راه معقول: فونتی که بازی برای متن UI استفاده می‌کند با یک فونت فارسی جایگزین شود. نام و محل آن فونت‌ها الان از داخل خود بازی معلوم است ولی فایل فیزیکی‌شان در کانتینر ~۲ گیگی بازی است و باید با `retoc` لیست/استخراج شود. کارهای ممکن بدون آن (فونت آماده، ساخت pak، تست رندر) انجام شده است.

## چیزهایی که تأیید شد (از فایل‌ها، نه حدس)

- ۱۷ فایل `DA_LocalizeTextData_*.uasset` داخل مود فقط جدول متن‌اند (مسیر `/Game/Bacchus/Text/`). هیچ اشاره‌ای به فونت، FontFace، Slate، TextStyle یا TTF در هیچ‌کدام نیست.
- هر جدول ۱۶ زبان دارد: `ja, en, zh-hans, zh-hant, ko, fr, de, pl, ru, pt-br, es, es-419, it, tr, th, uk`. فارسی در ستون `uk` (ایندکس ۱۵) است و کد زبان هم `uk` مانده؛ همان مسیر کاری مود اوکراینی.
- تنها جای نام فونت‌ها `DefaultGame.ini` بازی است (داخل `PersianTranslation_P.pak`):
  - `[/Script/Bacchus.BCS_DeveloperSettings_FontWarmup]`
    - `/Game/Bacchus/Gameplay/Font/Composite/Font_Main` — Typeface های `Default` و `Main`
    - `/Game/Bacchus/Gameplay/Font/Composite/Font_Heading` — Typeface `Main`
    - `/Game/Bacchus/Gameplay/Font/ShipporiAntiqueB1-Regular_Font` (ژاپنی)
    - `/Game/Bacchus/Gameplay/Font/MiSans-Demibold_Font` (چینی)
  - `[/Script/Bacchus.BCS_DeveloperSettings_ButtonGuide]` → `GlyphFont=/Game/Bacchus/Gameplay/Font/promptfont_Font` (آیکون دکمه‌ها، به فارسی ربطی ندارد)
  - `[/Script/UnrealEd.ProjectPackagingSettings]` → `+DirectoriesToAlwaysStageAsUFS=(Path="Slate")`
    - پوشه `Content/Slate` بازی به‌صورت فایل خام داخل کانتینر جاسازی شده؛ در UE تقریباً همیشه یعنی فونت‌های TTF در `Content/Slate/Fonts/...`. یعنی احتمال زیاد Font_Main/Font_Heading به همین TTFهای خام اشاره می‌کنند و جایگزینی‌شان نیاز به ویرایش asset ندارد.
- این فونت‌ها جزو مود نیستند؛ در کانتینر اصلی `Content/Paks/PUKEY_GODDESS_SHOT_TRICK-Windows.utoc` هستند.

## فونت ساخته شد و تست شد

- `fonts/Vazirmatn-DGR.ttf` (حدود ۱۲۳ کیلوبایت، ۱۳۴۷ گلیف، ۸۲۵ کاراکتر در cmap): Vazirmatn Regular + گلیف‌های گمشده‌ای که متن فارسی به آن‌ها نیاز دارد و در Vazirmatn نبود:
  - `■` `█` `●` (اسم سانسورشده الهه در `PAST_010_080/090` و `SYS_DIALOGUE_FEMMEART_03`)
  - `Ⅰ Ⅱ Ⅲ Ⅳ Ⅴ` (اسم روح‌ها، ۸۲ مورد)
  - `Р у с к и й` (اسم زبان روسی در منوی زبان)
  - این ۱۴ گلیف از DejaVuSans اضافه شده‌اند (هر دو فونت upem=2048، پس بدون تغییر اندازه). مجوز: Vazirmatn = SIL OFL 1.1، DejaVu = آزاد (Bitstream Vera + Public Domain) و اجازه بازتوزیع دارد.
- چک کامل: همه ۱۴۴۸ ترجمه فارسی با `Vazirmatn-DGR.ttf` پوشش داده می‌شوند به‌جز اسم زبان‌های تایلندی/چینی/کره‌ای/ژاپنی (`ไทย`, `简体中文`, `繁體中文`, `한국어`) که در فونت محلی دانور برایشان گلیف نبود.
- تست رندر (PIL + HarfBuzz) روی متن واقعی: «روح غرور Ⅰ»، «الهه باروی که پرستش می‌شد، ██ رفته بود»، «۹۹ راند بجنگ! ۵ راند مانده؟»، «Русский» — همه درست و چسبیده و راست‌به‌چپ رسم شدند (تصویر: `drunken-goddess-reflux/tmp/font_test.png`).
- برای چهار اسم زبان بالا دو راه: (الف) در ستون ۱۵ همین کلیدهای `SYS_05BTN_LNG_010/020/030/040/140` متن فارسی بگذاریم («ژاپنی»، «چینی ساده»، «چینی سنتی»، «کره‌ای»، «تایلندی») که تمیزترین راه است و گلیف CJK لازم نمی‌شود؛ (ب) افزودن فونت CJK، که حجم و دردسر دارد. پیشنهاد: (الف).

## ابزارها (آماده و تست‌شده)

- `tools/pakbuild.py` — خواندن/ساخت pak تک‌فایلی v11 (همان قالب مود اوکراینی). تست: pak مود اوکراینی را پارس و از صفر بازسازی کرد و خروجی بایت‌به‌بایت برابر اصل شد. ساخت pak با TTF هم تست شد (`python3 tools/pakbuild.py build "PUKEY_GODDESS_SHOT_TRICK/Content/Slate/Fonts/" "X.ttf" fonts/Vazirmatn-DGR.ttf out/Font_P.pak`). محدودیت فعلی: یک فایل در هر pak؛ اگر بازی چند TTF جدا داشت (Regular/Bold)، ساخت multi-entry لازم می‌شود (پارس قالبش را داریم، فقط باید پیاده شود).
- `tools/merge_font.py` — همان چیزی که فونت ترکیبی را می‌سازد (قابل تکرار).
- `tools/build_persian_mod.py` — سازنده مود متن (قبلاً).

## گزینه‌ها

A. **جایگزینی TTF خام با همان مسیر (بهترین).** pak مود با مسیر مجازی دقیق همان TTF بازی + `Vazirmatn-DGR.ttf`. بدون ویرایش asset، بدون تغییر فایل بازی. شرط: دانستن نام دقیق فایل TTF.
B. **اگر فونت داخل uasset باشد.** باید همان asset فونت از کانتینر دربیاید و با داده فونت جدید بازسازی شود یا sub-typeface فارسی اضافه شود؛ نیاز به فایل اصلی (retoc/FModel) و ریسک بیشتر.
C. **دست‌کاری گلیف فونت اصلی.** عملاً نه.

## قدم بعد: فقط یک لیست از بازی لازم است

کانتینر بازی `PUKEY_GODDESS_SHOT_TRICK-Windows.utoc` (~۲ گیگ) است؛ فرستادنش از ایران عملی نیست و لازم هم نیست. `retoc` (v0.1.5) قبلاً برایش فرستاده شده:

1. `retoc.exe list PUKEY_GODDESS_SHOT_TRICK-Windows.utoc > list.txt`
2. `findstr /i "font" list.txt > fonts.txt` (اگر خالی بود، `findstr /i ".ttf" list.txt`)

از روی نتیجه:

- اگر مسیرهایی مثل `Content/Slate/Fonts/xxx.ttf` دیدیم → همان نام‌ها را می‌گیریم، pak جایگزین ساخته می‌شود (گزینه A)، تست.
- اگر فقط `/Game/Bacchus/Gameplay/Font/...` دیدیم → همان چند asset باید دربیاید (`retoc to-legacy` روی ویندوز، بعد `retoc extract`) و بازسازی asset (گزینه B).
- اگر بازی چند فونت برای وزن‌های مختلف دارد → اول multi-entry در `pakbuild.py` پیاده شود.

## نکته‌ای که بعد از فونت می‌ماند: جهت متن

مود فعلی هیچ متنی رسم نمی‌کند، پس دربارهٔ جهت چیزی معلوم نیست. Slate خودش shaping و bidi را انجام می‌دهد (HarfBuzz)، ولی «پاراگراف راست‌به‌چپ و چیدمان آینه‌ای» به کالچر RTL وابسته است. اگر بعد از فونت متن آمد ولی چپ‌چین یا به‌هم‌ریخته بود، نسخهٔ `fa` لازم می‌شود و هر دو تغییر با هم:

1. در هر ۱۷ uasset نام کد ستون ۱۵ از `uk` به `fa` (لیست زبان‌های خود asset). این حدس است: احتمال زیاد بازی ستون را از روی کد کالچر پیدا می‌کند نه ایندکس؛ شاهدش این است که مود اوکراینی با `uk` در هر دو جا (asset و ini) کار می‌کند.
2. در `DefaultGame.ini`: `CultureName="fa"` (و `SteamLanguage` متناظر) به‌جای `uk`؛ pak بازسازی شود.
3. `+CulturesToStage` لازم نیست (مود اوکراینی هم uk را اضافه نکرد و کار می‌کند، چون LOCTABLE از DataAsset خوانده می‌شود نه از locres).

## نامعلوم‌ها (صادقانه)

- کدام فونت بالاخره برای متن UI استفاده می‌شود: Font_Main (Default/Main) یا Font_Heading.
- آیا فونت با نام فایل TTF لود می‌شود یا داخل FontFace asset جاسازی شده.
- آیا اولویت pak در `~mods` برای فایل‌های غیر-ini هم کار می‌کند (برای ini ثابت شده).
- رفتار RTL در ویجت‌های بازی.
