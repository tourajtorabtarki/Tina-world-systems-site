<!-- Status: DRAFT / RED-TEAM REQUIRED | Level: Beginner | Language: Persian -->
# از دامنهٔ رهاشده تا وب‌سایت آموزشی زنده
## Tina World Systems Education — داستان واقعی ساخت سایت Tina

Touraj قبلاً tinaworldsystems.com را خریده بود. دامنه وجود داشت، ولی پروژهٔ وب کنار گذاشته شده بود. داشتن Domain به معنی داشتن Website نبود. بعد تصمیم گرفتیم سایت را واقعاً راه‌اندازی کنیم و از همان تجربه برای دانشجویان آموزش بسازیم.
هر مرحله: Problem → Student Question → Simple Answer → What We Actually Did → Evidence → Reality Test → PASS/FAIL/UNKNOWN → Lesson

## سؤال ۱: من Domain خریده‌ام. پس چرا Website ندارم؟
Problem: دامنه هست، سایت نیست. Simple Answer: دامنه (Domain) فقط نام است؛ DNS نام را به مقصد وصل می‌کند؛ میزبانی (Hosting) جایی است که فایل‌ها نگهداری و تحویل داده می‌شوند. هیچ تشبیهی تعریف فنی نیست.
What We Actually Did: دامنه و ایمیل نزد Porkbun بودند؛ برای فایل‌های سایت GitHub Pages انتخاب شد.
Evidence: قبل از راه‌اندازی، سایت روی دامنه باز نمی‌شد (مشاهدهٔ Touraj). Reality Test: باز کردن دامنه در مرورگر. نتیجه: FAIL در آن زمان. Lesson: Domain ≠ Website.

## سؤال ۲: GitHub چیست و چرا پروژهٔ سایت را آنجا گذاشتیم؟
Repository پوشهٔ پروژه با تاریخچهٔ تغییرات است؛ Source فایل‌های اصلی سایت‌اند؛ Commit ثبت یک نسخه از تغییرات است؛ Push فرستادن commitها به GitHub است؛ GitHub Pages فایل‌های repository را به‌صورت وب‌سایت static منتشر می‌کند.
What We Actually Did: repository عمومی tina-world-systems-site ساخته و index.html و CNAME پوش شدند (commit 6465636c). Lesson: اول source یک جای مشخص داشته باشد.

## سؤال ۳: اگر فایل روی GitHub باشد یعنی سایت Live است؟
نه. Source Ready ≠ Website Live. Reality Test: URL عمومی را در مرورگر باز کن و صفحهٔ درست را ببین؛ وجود فایل در repository کافی نیست.

## سؤال ۴ تا ۶: index.html چیست؟ چرا مرورگر صفحهٔ اصلی را پیدا می‌کند؟ HTML/CSS/JavaScript چه فرقی دارند؟
index.html نام رایجی برای فایل ورودی صفحهٔ اصلی سایت‌های static است. اینکه یک platform دقیقاً چگونه فایل ورودی را انتخاب می‌کند باید از مستندات همان platform بررسی شود. HTML ساختار، CSS ظاهر و چیدمان، JavaScript زبان برنامه‌نویسی وب برای رفتار و منطق است (در این آموزش تمرکز روی مرورگر).

## سؤال ۷ و ۸: repository چگونه Website می‌شود؟ Settings → Pages مخصوص چیست؟
با فعال‌کردن GitHub Pages، GitHub فایل‌های branch انتخاب‌شده را منتشر می‌کند. مسیر Settings → Pages مخصوص GitHub Pages است؛ providerهای دیگر ممکن است مسیر متفاوتی داشته باشند.
What We Actually Did: Touraj Pages را از branch اصلی فعال کرد. Evidence: گزارش او و مشاهدهٔ مستقل سایت زنده.

## سؤال ۹: چطور tinaworldsystems.com را به سایت GitHub وصل کنم؟
Domain، DNS، GitHub Pages و Custom Domain را جدا نگه دار: نام دامنه نزد Porkbun، رکوردهای DNS مسیر را نشان می‌دهند، GitHub Pages فایل‌ها را تحویل می‌دهد، Custom Domain تنظیم GitHub برای شناختن نام توست. جزئیات از مستندات رسمی GitHub خوانده شود.
What We Actually Did: رکوردهای A دامنهٔ اصلی به GitHub Pages و CNAME برای www تنظیم شدند؛ رکوردهای ایمیل دست نخوردند. Reality Test: https://tinaworldsystems.com باز شد (200). Website delivery on the custom domain: PASS. این verdict سلامت Email یا HTTPS enforcement را ثابت نمی‌کند.

## سؤال ۱۰ تا ۱۳: DNS چیست؟ A record؟ CNAME؟ چرا نتیجه فوراً همه‌جا یکسان نیست؟
DNS سامانهٔ نگاشت نام دامنه به منابع شبکه است؛ «دفتر آدرس» فقط analogy است. A record نام را به نشانی IPv4 وصل می‌کند. CNAME نام را به نام دیگری وصل می‌کند. طبق مستندات GitHub، تغییرات DNS ممکن است تا ۲۴ ساعت برای propagation زمان نیاز داشته باشند؛ پس نتیجه ممکن است مدتی همه‌جا یکسان نباشد.
Reality Note: سه زمان را یکی ندان: DNS propagation (طبق GitHub Docs تا ۲۴ ساعت)، HTTPS availability پس از تنظیم custom domain (طبق GitHub troubleshooting تا یک ساعت) و availability گزینهٔ Enforce HTTPS (طبق GitHub Docs تا ۲۴ ساعت) سه وضعیت متفاوت‌اند و باید جدا بررسی شوند؛ این‌ها یک تایمر واحد نیستند.

## سؤال ۱۴: اگر Website مشکل داشت، همهٔ DNS records را پاک کنم؟
NO. DNS ممکن است همزمان سرویس‌های مستقل را پشتیبانی کند. Email و Website سرویس‌های معماری جدا هستند. A/AAAA/CNAME/MX/SPF/DKIM/DMARC نقش‌های یکسان ندارند. هیچ رکوردی را فقط چون نمی‌دانی چیست حذف نکن.
## سؤال ۱۵: چرا Website PASS سلامت Email را ثابت نمی‌کند؟
Website Works ≠ Email Works. هر کدام Reality Test مستقل دارد. در پروژهٔ Tina سلامت ایمیل پس از تغییر DNS هنوز UNKNOWN است تا تست مستقل انجام شود.

## سؤال ۱۶: GitHub گفت deployment موفق است. تمام شد؟
نه. Build Success ≠ Correct Result. تست کن: URL، صفحهٔ درست، موبایل، لینک‌ها، دانلودها، HTTPS، regression.

## سؤال ۱۷: چرا Education را اول جدا منتشر کردیم؟
بعد از راه‌اندازی سایت، تجربهٔ ساخت خودش آموزش شد: Student Guide فارسی و English، Quick Referenceها، و Education در مسیر مستقل /education/web-basics/ قرار گرفت و ابتدا Homepage دست نخورد. دلیل: کاهش regression surface؛ اول direct URL تست می‌شود، بعد اگر PASS شد Homepage integration.

## سؤال ۱۸ و ۱۹: PDF bug واقعی — اگر URL فایل 200 بدهد یعنی فایل سالم است؟
داستان بدون پنهان‌کردن اشتباه: اول گزارش شد PDFها HTTP 200 دارند، اما Reality Test واقعی روی iPhone نشان داد Correct Result مشکل دارد. Root cause: روش upload فایل‌های binary اشتباه بود و فایل‌هایی که ظاهراً PDF نام داشتند Correct Binary Result نبودند (متن base64 ذخیره شده بود).
نه: HTTP 200 ≠ Correct File. تست: Content-Type، فرمت واقعی فایل، حجم، hash، بازشدن/render، محتوای درست. بعد از اصلاح، هر چهار فایل از URL عمومی دانلود و hashشان با نسخهٔ محلی یکی شد. PASS.
چرا Reality Test انسانی مهم بود؟ چون Success signal مشکل Correct Result را پنهان کرده بود. Success ≠ Correct Result.

## سؤال ۲۰: روی کامپیوتر درست است، موبایل هم حتماً درست است؟
نه. One Device Works ≠ Global Reality. Browser، viewport، cache، client state و URL استفاده‌شده Possible Causes هستند، نه Fact، مگر Evidence داشته باشی.

## سؤال ۲۱: چرا Safari ممکن است (1) به نام فایل اضافه کند؟
Observed Reality پروژه: نام دانلود گاهی پسوند (1) داشت و نام قبلی دیده شد، در حالی که href، نام فایل در repository و public URL درست بودند و Content-Disposition وجود نداشت. علت دقیق رفتار browser از source معتبر در این پروژه ثابت نشده است: UNKNOWN. درس: filename، content و server path سه observation جدا هستند؛ هر سه را جدا verify کن.

## سؤال ۲۲: چرا لینک Education را بلافاصله به Homepage اضافه نکردیم؟
Staged publication: Education direct URL → Downloads → Mobile → Correct content → Regression check → Homepage link. بعد Homepage → Education → Download به‌عنوان Final Chain Test اجرا و PASS شد.

## سؤال ۲۳ تا ۲۸: HTTPS
درس PASS‌شدهٔ HTTPS Reality در همین مسیر است (lesson-https-reality-fa.md) و اینجا duplicate نمی‌شود. خلاصه: سایت بازشدن ≠ HTTPS Enforced؛ certificate در احراز هویت سایت نقش دارد؛ Enforce HTTPS گزینهٔ GitHub برای انتقال HTTP به HTTPS است؛ طبق مستندات رسمی GitHub پس از تنظیم custom domain ممکن است تا ۲۴ ساعت طول بکشد تا این گزینه available شود؛ تفاوت iPhone و computer Possible Causes است نه Fact؛ PASS واقعی یعنی HTTP URL → Redirect → HTTPS → Correct site → No regression. وضعیت نهایی enforcement در Tina همان است که Reality فعلی نشان می‌دهد و UNKNOWN به PASS ارتقا داده نمی‌شود.

## از کجا به کجا رسیدیم؟
BEFORE: Domain owned؛ Website state not established / not live in the earlier documented state؛ Hosting architecture unresolved؛ GitHub publishing path not yet established in that earlier state؛ Education not published؛ HTTPS Reality not established.
NOW (فقط با Evidence): Website published؛ GitHub Pages connected؛ Custom domain connected؛ Homepage live؛ Education linked from Homepage؛ Persian Student Guide؛ English Student Guide؛ Persian Quick Reference؛ English Quick Reference؛ HTTPS Reality Lesson FA؛ HTTPS Reality Lesson EN؛ Mobile Reality tests performed؛ PDF delivery failure found through Reality Test and corrected؛ HTTPS enforcement final state remains whatever current Reality indicates — UNKNOWN is not upgraded to PASS.

## Tina Education Rule
Every Real Problem Can Become a Lesson — اما فقط وقتی: Observed Problem → Evidence → Diagnosis → Correction → Independent Reality Test → Lesson. اگر Diagnosis اثبات نشده، Lesson آن قسمت را UNKNOWN نگه می‌دارد.
