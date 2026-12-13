<!-- Edition: University Edition v1.0 | Level: Beginner | Language: Persian | Status: Release Candidate -->
# Tina World Systems Education
## روش‌های مدرن ساخت و انتشار وب‌سایت
### راهنمای مقدماتی دانشجویان
### University Edition v1.0 — Level: Beginner
Prepared by Tina World Systems Education — Educational Guide
راهنمای آموزشی مستقل؛ هیچ ادعای accreditation یا تأیید دانشگاهی ندارد.

## این جزوه چه چیزی را آموزش می‌دهد؟
مفهوم وب، تشخیص دامنه (Domain) و DNS و میزبانی (Hosting)، آشنایی مقدماتی با HTML و CSS و JavaScript، تفاوت Static و Dynamic، زمان نیاز به سمت سرور (Backend)، روش‌های مدرن انتشار، انتشار اولین سایت واقعی، بررسی Reality سایت، اصول اولیهٔ امنیت و Secret، و انتخاب مسیر یادگیری بعدی.
روش یادگیری هر فصل: Learn → Try → Observe → Explain

## این جزوه چه چیزی را آموزش نمی‌دهد؟
امنیت کامل production، مهندسی پیشرفتهٔ backend، DevOps حرفه‌ای، مدیریت database و penetration testing. این جزوه مقدمه است.

## فصل ۱: وب از چه قطعاتی ساخته شده؟
Concept: وب‌سایت مجموعه‌ای از صفحه‌ها زیر یک نام است. دامنه (Domain) نام سایت است؛ DNS نام را به مقصد وصل می‌کند؛ هاستینگ (Hosting) جایی است که فایل‌ها نگهداری و تحویل داده می‌شوند؛ سرور (Server) به درخواست مرورگر جواب می‌دهد؛ مخزن (Repository) پوشهٔ پروژه با تاریخچهٔ تغییرات است؛ Frontend بخش قابل مشاهده در مرورگر و Backend منطق سمت سرور است؛ Database محل نگهداری منظم داده‌هاست. تشبیه خانه و آدرس فقط برای فهم است، نه تعریف فنی.
Example: در یک سایت واقعی، نام دامنه با محل فایل‌ها یکی نیست.
Reality Note: داشتن دامنه یعنی سایت داری؟ نه؛ باید جداگانه verify شود که صفحه واقعاً باز می‌شود.
Try It: برای یک سایت دلخواه، دامنه و هاستینگش را جدا نام ببر.
Check Yourself: DNS چه کاری می‌کند؟

## فصل ۲: HTML، CSS، JavaScript
Concept: HTML ساختار صفحه است؛ CSS ظاهر و چیدمان؛ JavaScript زبان برنامه‌نویسی وب برای رفتار، منطق و تعامل است و در این جزوه تمرکز روی اجرای آن در مرورگر است.
Example: تیتر با HTML، رنگش با CSS، واکنش دکمه با JavaScript.
Reality Note: JavaScript فقط «تغییر صفحه» نیست؛ منطق برنامه هم با آن نوشته می‌شود.
Try It: یک تیتر بنویس، رنگش کن، یک دکمهٔ تعاملی اضافه کن.
Check Yourself: هر سه زبان چه نقشی دارند؟

## فصل ۳: Static و Dynamic
Concept: سایت Static از فایل‌های آماده تشکیل شده: portfolio، رزومه، سایت سادهٔ شرکت، مستندات. بسیاری از قابلیت‌هایی مثل login، دادهٔ خصوصی، database و منطق محرمانه به backend یا managed service مناسب نیاز دارند؛ لزوماً backend اختصاصی خودت نه.
Example: صفحهٔ معرفی شرکت static کافی است؛ پنل کاربری به backend یا سرویس managed نیاز دارد.
Reality Note: بعضی تعامل‌ها با JavaScript در مرورگر و بدون backend انجام می‌شوند.
Try It: سه مثال را طبقه‌بندی کن: static، backend، یا managed service.
Check Yourself: چرا secret نباید در frontend باشد؟

## فصل ۴: روش‌های مدرن انتشار
Concept: Static hosting فایل آماده تحویل می‌دهد؛ Git-connected hosting با هر push منتشر می‌کند؛ Website builderها low-code/no-code هستند و قابلیتشان بسته به ابزار و نیاز متفاوت است؛ Shared hosting هاست اشتراکی کلاسیک است؛ VPS سرور مجازی خودت است؛ Serverless و Edge platformها اجرا را بدون مدیریت مستقیم سرور می‌دهند و قابلیت backendشان Depends on platform است؛ Managed backend serviceها authentication و database آماده می‌دهند. نام providerها فقط مثال‌اند، نه تبلیغ.
Example: GitHub Pages نمونهٔ static hosting از repository است.
Reality Note: قابلیت هر provider را از مستندات رسمی خودش بخوان؛ ادعای provider تا وقتی تست نکرده‌ای، Fact تو نیست.
Try It: برای پروژه‌ات یک روش انتخاب کن و دلیلش را در دو جمله بنویس.
Check Yourself: کدام روش مدیریت سرور می‌خواهد؟

## فصل ۵: انتخاب معماری با کمترین پیچیدگی
Concept: Use the simplest architecture that satisfies the real requirement. پیچیدگی افتخار نیست.
Example: Portfolio ساده → Static. سایت شرکتی ساده → Static. Login و دادهٔ خصوصی → Managed/backend capability. پردازش اختصاصی طولانی → ممکن است backend/server runtime مناسب لازم باشد.
Reality Note: معماری پیچیده‌تر یعنی خرابی و نگهداری بیشتر، بدون سود واقعی.
Try It: برای سه سناریو ساده‌ترین معماری را انتخاب کن.
Check Yourself: چرا برای یک صفحهٔ ساده VPS انتخاب خوبی نیست؟

## فصل ۶: Serverless ≠ No Servers
Concept: سرورها هنوز وجود دارند. تفاوت این است که developer لزوماً آن سرورها را مستقیم provision، patch و scale نمی‌کند.
Example: function کوچکی که با هر درخواست روی زیرساخت provider اجرا می‌شود.
Reality Note: «بدون سرور» شعار بازاریابی است؛ مسئولیت دقیق را مستندات provider مشخص می‌کند.
Try It: تفاوت «سرور نیست» و «من سرور مدیریت نمی‌کنم» را توضیح بده.
Check Yourself: در serverless چه چیزی هنوز با توست؟ (کد و داده و قرارداد.)

## فصل ۷: مطالعهٔ موردی واقعی — Tina World Systems
Concept: اجزای مستقل به هم وصل شدند: Domain و DNS و Email نزد یک provider؛ Repository و Static Hosting نزد GitHub؛ Custom Domain روی همان دامنه؛ TLS/HTTPS از پلتفرم هاستینگ. ایمیل و وب‌سایت از نظر معماری سرویس‌های جداگانه‌اند و سلامت هرکدام باید مستقل Reality-test شود.
Example و درس: تغییر Website DNS نباید کورکورانه Email DNS (رکوردهای MX و مانند آن) را خراب کند.
Reality Note: موفقیت وب‌سایت جدا از سلامت ایمیل verify می‌شود.
Try It: هفت قطعهٔ این معماری را فهرست کن.
Check Yourself: چرا حذف رکورد MX خطرناک است؟

## فصل ۸: پشت صحنه و HTTPS
Concept: دانشجو می‌نویسد → Repository → Hosting منتشر می‌کند. کاربر دامنه را می‌زند → Browser از DNS مقصد را می‌پرسد → Hosting صفحه را تحویل می‌دهد. HTTPS از TLS برای ارتباط امن استفاده می‌کند و certificate در احراز هویت سایت نقش دارد.
Example: قفل کنار آدرس در مرورگر نشانهٔ همین اتصال است.
Reality Note: HTTPS سالم یعنی اتصال امن است، نه اینکه backend حتماً امن است.
Try It: زنجیره را در چهار قدم با زبان خودت توضیح بده.
Check Yourself: certificate چه نقشی دارد؟

## فصل ۹: Lab — اولین سایتت را منتشر کن
Do: یک repository عمومی بساز. Why: source و تاریخچه‌اش یک جای مشخص داشته باشد.
Do: فایل index.html با یک تیتر بساز. Why: صفحهٔ ورودی سایت همین فایل است.
Do: در تنظیمات هاستینگ، انتشار از branch اصلی را فعال کن (در GitHub Pages مسیر Settings → Pages است؛ مسیر سایر hosting providerها ممکن است متفاوت باشد). Why: فایل‌ها باید از repository به هاستینگ برسند.
Do: URL منتشرشده را باز کن. Why: پیام موفقیت کافی نیست؛ Reality را ببین.
Do (اختیاری پیشرفته): Custom domain با تنظیم DNS. Why: نام خودت روی سایت باشد؛ رکوردهای ایمیل را دست نزن.
Reality Test پایان Lab: URL opens? Correct content? Mobile works? HTTPS status? No secrets exposed?
Check Yourself: اگر URL باز نشد، اول چه چیزی را بررسی می‌کنی؟

## فصل ۱۰: امنیت و Secret
Concept: Password و API key داخل repository عمومی نگذار؛ database password داخل JavaScript نگذار؛ سند شخصی منتشر نکن؛ رکورد DNS را بدون فهم حذف نکن؛ هشدار HTTP را نادیده نگیر.
Example: repository عمومی یعنی هرکس فایل‌ها را می‌بیند؛ secret لو رفته باید عوض شود، حذف از repo کافی نیست.
Reality Note: پیام موفقیت مساوی Reality نیست.
Try It: سه مورد را انتخاب کن و پیامد هرکدام را بنویس.
Check Yourself: چرا حذف secret از repo کافی نیست؟

## فصل ۱۱: Reality Test دانشجو
Concept: Source Ready ≠ Website Live؛ Website Live ≠ HTTPS Working؛ HTTPS Working ≠ Backend Secure؛ Build Success ≠ Correct Result.
Example: سایت باز می‌شود ولی HTTPS خراب است — هنوز PASS نیست.
Try It: چک‌لیست را روی سایت خودت اجرا کن: URL، محتوا، HTTPS، موبایل، لینک‌ها، نبود secret، سلامت سرویس‌های قبلی.
Check Yourself: چهار نابرابری را از حفظ بگو.

## فصل ۱۲: Failure Intelligence — عیب‌یابی
مدل هر خرابی: Observed Problem → Known Evidence → Possible Causes → What to Check → What Not to Assume.
- 404: Pages خاموش، branch اشتباه، فایل ورودی گمشده → تنظیمات انتشار را چک کن؛ فرض نکن سایت نابود شده.
- DNS failure: تنظیمات DNS و وضعیت propagation را بررسی کن؛ فرض نکن دامنه از دست رفته.
- TLS pending: certificate در حال صدور → صبر کن؛ فرض نکن DNS خراب است.
- Broken CSS/image: مسیر فایل اشتباه → path را چک کن.
- Wrong branch/source: انتشار از جای اشتباه → تنظیمات را با repository مقایسه کن.
- Exposed secret: فوراً rotate کن؛ فرض نکن حذف کافی است.
- Email failure after DNS change: رکورد MX آسیب دیده → رکوردهای ایمیل را برگردان؛ فرض نکن وب‌سایت مقصر است.
Try It (Break/Fix): در محیط تمرینی یک مسیر تصویر را عمداً اشتباه کن، علتش را پیدا و درستش کن.
Check Yourself: برای 404 سه علت ممکن نام ببر.

## فصل ۱۳: جدول مقایسه
| Method | Difficulty | Coding | Server Mgmt | Good For | Backend | Custom Domain | Limitation |
|---|---|---|---|---|---|---|---|
| Static hosting | کم | بله | نه | سایت static | نه | بله | فقط static |
| Static/Edge platform | کم | بله | نه | سایت + function سبک | Depends on platform | بله | محدودیت پلتفرم |
| Website builder | خیلی کم | low/no-code | نه | شروع سریع | محدود | بله | کنترل کم |
| Shared hosting | متوسط | گاهی | کم | سایت کلاسیک | بله | بله | انعطاف کم |
| VPS | زیاد | بله | بله | کنترل کامل | بله | بله | نگهداری با تو |
| Serverless platform | متوسط | بله | نه | اپ مدرن | بله | بله | وابستگی به provider |
Try It (Compare): دو ردیف را برای پروژه‌ات مقایسه کن.

## فصل ۱۴: فرهنگ لغت و مسیر یادگیری
HTML ساختار؛ CSS ظاهر؛ JavaScript زبان برنامه‌نویسی وب؛ Domain نام سایت؛ DNS سامانه‌ای برای نگاشت نام‌های دامنه به اطلاعات موردنیاز شبکه (تشبیه «دفتر آدرس» فقط analogy است)؛ Hosting محل فایل‌ها؛ Server پاسخ‌دهنده؛ Static فایل آماده؛ Dynamic محتوا یا رفتاری که می‌تواند هنگام اجرا بر اساس داده، کاربر یا منطق برنامه تغییر کند؛ Frontend سمت کاربر؛ Backend سمت سرور؛ API قرارداد برنامه‌ها؛ Database نگهدارندهٔ داده؛ Repository پروژه با تاریخچه؛ Git ابزار تاریخچه؛ CDN تحویل نزدیک کاربر؛ TLS پروتکلی که HTTPS برای ارتباط امن از آن استفاده می‌کند و certificate در احراز هویت سایت نقش دارد؛ HTTPS وب امن؛ Deployment انتشار؛ CI/CD ساخت و انتشار خودکار؛ Serverless اجرا بدون مدیریت مستقیم سرور؛ Function قطعه‌کد رویدادی؛ Object Storage نگهداری فایل؛ Authentication اثبات هویت؛ Secret راز؛ Environment Variable تنظیم بیرون از کد.
مسیر: Level 0 وب چطور کار می‌کند؛ 1 HTML؛ 2 CSS؛ 3 JavaScript؛ 4 Git؛ 5 انتشار static؛ 6 دامنه و DNS و HTTPS؛ 7 API؛ 8 Database و Authentication؛ 9 Serverless در برابر سرور سنتی؛ 10 پروژهٔ full-stack کوچک.
Try It: سطح فعلی‌ات و قدم بعدی را بنویس.

## پروژهٔ نهایی: Build and Publish Your First Website
یکی را انتخاب کن: Portfolio، Class Project، Résumé، یا Simple Organization Page.
یک صفحه بساز، در repository بگذار، منتشر کن، URL تحویل بده، Reality checklist را اجرا کن، معماری را در یک پاراگراف توضیح بده، و بگو اگر روزی database لازم شد چه چیزی باید تغییر کند.

## Final Student Checklist
باید بتوانی توضیح دهی: Domain چیست؟ DNS چیست؟ Hosting چیست؟ Frontend و Backend چه فرقی دارند؟ Static و Dynamic چه فرقی دارند؟ چرا secret نباید در repository عمومی باشد؟ و چطور Reality سایتت را خودت verify می‌کنی؟

## Sources
- MDN Web Docs — "How the Web works": https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works
- MDN Web Docs — HTML/CSS/JavaScript basics: https://developer.mozilla.org/en-US/docs/Learn_web_development
- GitHub Docs — "About GitHub Pages": https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages
- GitHub Docs — "Creating a GitHub Pages site": https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
- GitHub Docs — "Managing a custom domain for your GitHub Pages site": https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site
- GitHub Docs — "Securing your GitHub Pages site with HTTPS": https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https
قابلیت متغیر هر provider از مستندات رسمی همان provider خوانده شود؛ قیمت و limit در این جزوه نیامده است.
