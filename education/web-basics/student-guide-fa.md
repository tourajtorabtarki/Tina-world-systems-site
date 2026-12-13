# روش‌های مدرن ساخت و انتشار وب‌سایت — جزوهٔ دانشجویی

## فصل ۱: از صفر شروع کنیم
- **وب‌سایت (Website)**: مجموعه‌ای از صفحه‌ها زیر یک نام. تشبیه: یک خانه.
- **صفحهٔ وب (Web Page)**: یک صفحه از آن خانه؛ یک اتاق.
- **مرورگر (Browser)**: برنامه‌ای که صفحه را نشان می‌دهد؛ پنجرهٔ نگاه تو.
- **دامنه (Domain)**: نام سایت، مثل tinaworldsystems.com؛ آدرس خانه.
- **DNS**: دفترچهٔ آدرس اینترنت؛ نام را به مقصد وصل می‌کند.
- **هاستینگ (Hosting)**: جایی که فایل‌های سایت نگهداری و تحویل داده می‌شوند؛ خود ساختمان.
- **سرور (Server)**: کامپیوتری که به درخواست مرورگر جواب می‌دهد.
- **مخزن (Repository)**: پوشهٔ پروژه با تاریخچهٔ تغییرات (Git).
- **Frontend**: بخشی که کاربر می‌بیند و در مرورگر اجرا می‌شود.
- **Backend**: منطق سمت سرور که کاربر نمی‌بیند.
- **Database**: محل نگهداری منظم داده‌ها.
تشبیه‌ها برای فهم‌اند؛ تعریف فنی همان جملهٔ اول هر مورد است.
تمرین: برای یک سایت دلخواه، دامنه و هاستینگش را جدا نام ببر.

## فصل ۲: سه زبان پایه
- HTML = ساختار (structure): تیتر، پاراگراف، لینک، تصویر.
- CSS = ظاهر (presentation): رنگ، فاصله، چیدمان.
- JavaScript = رفتار در مرورگر (behavior): کلیک، تغییر صفحه بدون بارگذاری دوباره.
تمرین: یک تیتر HTML بنویس، با CSS رنگش کن، با JavaScript یک دکمه اضافه کن.

## فصل ۳: Static در برابر Dynamic
سایت Static از فایل‌های آماده تشکیل شده: portfolio، رزومه، سایت سادهٔ شرکت، مستندات، landing page.
وقتی login، دادهٔ خصوصی هر کاربر، عملیات database، secret سمت سرور یا API اختصاصی لازم است، backend لازم می‌شود.
اما مطلق‌گویی نکن: خیلی از تعامل‌ها با JavaScript در مرورگر و بدون backend انجام می‌شوند.
تمرین: برای هر مثال بگو static کافی است یا backend لازم است و چرا.

## فصل ۴: روش‌های انتشار
- **GitHub Pages**: هاستینگ static از داخل repository؛ برای دانشجوی کدنویس عالی؛ مدیریت سرور ندارد؛ custom domain دارد؛ backend ندارد.
- **Static/Edge hosting platforms** (مثل Cloudflare Pages، Netlify، Vercel): انتشار از Git با CDN و TLS آماده؛ بعضی‌ها function هم دارند.
- **Website builders** (مثل WordPress.com، Wix): بدون کدنویسی؛ سریع، ولی کنترل کمتر.
- **Shared hosting سنتی**: هاست اشتراکی با پنل؛ برای سایت‌های کلاسیک.
- **VPS**: سرور مجازی خودت؛ کنترل کامل، ولی patch و امنیت و نگهداری با توست.
- **Serverless/Full-stack platforms**: frontend و function و database managed کنار هم.
- **Local only**: فقط روی کامپیوتر خودت؛ برای یادگیری، نه انتشار.
هر روش را وقتی انتخاب نکن که نیازت را پوشش نمی‌دهد: مثلاً Pages برای login و database کافی نیست؛ VPS برای یک صفحهٔ ساده زیادی است.

## فصل ۵: درخت تصمیم
فقط یک صفحهٔ ساده می‌خواهی؟ → Static hosting.
می‌خواهی کدنویسی یاد بگیری؟ → GitHub Pages یا static platform.
login/database لازم داری؟ → Backend یا managed service.
می‌خواهی مدیریت سرور یاد بگیری؟ → VPS تمرینی.
اصلاً کدنویسی نمی‌خواهی؟ → Website builder.

## فصل ۶: مطالعهٔ موردی واقعی — Tina World Systems
دامنه tinaworldsystems.com و ایمیل شرکت نزد Porkbun است؛ source در GitHub repository است؛ هاستینگ static با GitHub Pages است؛ HTTPS با TLS همان پلتفرم برقرار شد؛ ایمیل شرکت touraj@tinaworldsystems.com است.
درس: Domain، email، source و hosting چهار چیز جدا هستند و لازم نیست یک شرکت همه را کنترل کند.

## فصل ۷: پشت صحنه
دانشجو سایت را می‌نویسد → Repository → Hosting platform → DNS → Domain → Browser.
و HTTPS یعنی اتصال مرورگر به هاستینگ رمزگذاری و هویتش تأیید می‌شود (TLS).

## فصل ۸: Lab — اولین سایتت را منتشر کن
۱) یک repository عمومی بساز. ۲) فایل index.html با یک تیتر بساز. ۳) در Settings → Pages انتشار از branch اصلی را فعال کن. ۴) URL منتشرشده را باز کن و ببین. ۵) Custom domain مرحلهٔ پیشرفتهٔ اختیاری است.
هیچ password یا secret داخل source نگذار.

## فصل ۹: مسیرهای دیگر
- No-Code Beginner: با builder شروع کن.
- Static Coding Beginner: HTML/CSS/JS + Pages.
- Managed/Serverless Beginner: بعد از static، یک API کوچک با function تجربه کن.
- Traditional Server Student: Linux و مدیریت سرور روی VPS تمرینی.

## فصل ۱۰: Serverless بدون تبلیغات
Serverless یعنی سروری وجود ندارد؟ نه. یعنی تو مستقیم سرور زیرین را مدیریت نمی‌کنی؛ مسئولیت دقیق به provider بستگی دارد.

## فصل ۱۱: کارهایی که نباید بکنی
Password و API key داخل GitHub نگذار؛ database password داخل JavaScript نگذار؛ سند شخصی منتشر نکن؛ رکورد DNS را بدون فهم حذف نکن؛ رکوردهای MX ایمیل را هنگام تغییر DNS سایت پاک نکن؛ هشدار HTTP را نادیده نگیر؛ پیام موفقیت را مساوی Reality فرض نکن.

## فصل ۱۲: Reality Test دانشجو
Source Ready ≠ Website Live؛ Website Live ≠ HTTPS Working؛ HTTPS Working ≠ Backend Secure؛ Build Success ≠ Correct Result.
چک کن: URL باز می‌شود؟ محتوا درست است؟ HTTPS سالم است؟ موبایل درست است؟ لینک‌ها کار می‌کنند؟ چیز محرمانه‌ای public نشده؟ سرویس‌های قبلی (مثل ایمیل) سالم مانده‌اند؟

## فصل ۱۳: خرابی‌های رایج
- 404: Pages فعال نیست، branch اشتباه، یا فایل ورودی نیست → تنظیمات را verify کن؛ فرض نکن سایت خراب است.
- DNS resolve نمی‌شود: رکورد اشتباه یا propagation → صبر و بررسی رکورد؛ فرض نکن دامنه از دست رفته.
- TLS pending: certificate در حال صدور → صبر کن؛ فرض نکن DNS خراب است.
- تصویر/CSS لود نمی‌شود: مسیر فایل اشتباه → path را چک کن.
- Secret لو رفته: فوراً عوضش کن؛ حذف از repo کافی نیست.

## فصل ۱۴: چه چیزی عوض شده؟
امروز لازم نیست اول سرور مدیریت کنی: انتشار متصل به Git، static hosting و CDN، TLS آماده، preview deployment، serverless function، database و authentication managed، object storage و CI/CD آماده وجود دارد. این‌ها ابزارند، نه جادو.

## فصل ۱۵: سرور واقعی کجا معنا دارد؟
یادگیری Linux و مدیریت سرور، پردازش طولانی، runtime خاص، کنترل پایدار، یا وقتی محدودیت managed/serverless جواب نمی‌دهد.

## فصل ۱۶: جدول مقایسه
| Method | Difficulty | Coding | Server Mgmt | Good For | Backend | Custom Domain | Limitation |
|---|---|---|---|---|---|---|---|
| GitHub Pages | کم | بله | نه | سایت static | نه | بله | فقط static |
| Static/Edge platform | کم | بله | نه | سایت + function سبک | محدود | بله | محدودیت پلتفرم |
| Website builder | خیلی کم | نه | نه | شروع سریع | محدود | بله | کنترل کم |
| Shared hosting | متوسط | گاهی | کم | سایت کلاسیک | بله | بله | انعطاف کم |
| VPS | زیاد | بله | بله | کنترل کامل | بله | بله | نگهداری با تو |
| Serverless platform | متوسط | بله | نه | اپ مدرن | بله | بله | وابستگی به provider |

## فصل ۱۷: فرهنگ لغت
HTML ساختار صفحه؛ CSS ظاهر؛ JavaScript رفتار مرورگر؛ Domain نام سایت؛ DNS دفتر آدرس؛ Hosting محل فایل‌ها؛ Server پاسخ‌دهنده به درخواست؛ Static فایل آماده؛ Dynamic ساخته‌شده با دادهٔ زنده؛ Frontend سمت کاربر؛ Backend سمت سرور؛ API قرارداد ارتباط برنامه‌ها؛ Database نگهدارندهٔ داده؛ Repository پوشهٔ پروژه با تاریخچه؛ Git ابزار تاریخچه؛ GitHub میزبان repository؛ CDN شبکهٔ تحویل نزدیک کاربر؛ TLS رمزگذاری اتصال؛ HTTPS وب امن؛ Deployment انتشار؛ CI/CD ساخت و انتشار خودکار؛ Serverless اجرا بدون مدیریت سرور؛ Function قطعه‌کد کوچک اجراشونده با رویداد؛ Object Storage نگهداری فایل؛ Authentication اثبات هویت؛ Secret راز مثل کلید؛ Environment Variable تنظیم بیرون از کد.

## فصل ۱۸: مسیر یادگیری
Level 0 وب چطور کار می‌کند؛ 1 HTML؛ 2 CSS؛ 3 JavaScript؛ 4 Git و Repository؛ 5 انتشار static؛ 6 دامنه و DNS و HTTPS؛ 7 API؛ 8 Database و Authentication؛ 9 Serverless در برابر سرور سنتی؛ 10 پروژهٔ full-stack کوچک.
برای اولین سایت لازم نیست همه را طی کنی.

## منابع
MDN Web Docs (developer.mozilla.org)، GitHub Docs (docs.github.com)، مستندات رسمی هر پلتفرم.
