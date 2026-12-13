<!-- Edition: University Edition v1.0 | Level: Beginner | Language: Persian | Status: Release Candidate -->
# Tina World Systems Education
## وقتی سایت باز می‌شود ولی HTTPS هنوز آماده نیست
### When the Website Works but HTTPS Is Not Ready Yet
Level: Beginner — Educational Guide

اصل آموزشی: «Site Opens» ≠ «HTTPS Is Enforced»

این مراحل جدا هستند:
Domain → DNS → Hosting → Website Live → DNS Check → TLS Certificate → HTTPS Available → Enforce HTTPS → HTTP Redirects to HTTPS → Final Reality Test

## ۱. داستان ساده
دانشجو سایت را منتشر کرده است. سایت روی گوشی باز می‌شود، ولی روی یک کامپیوتر مرورگر «Not secure» نشان می‌دهد. دانشجو فکر می‌کند سایت خراب شده است.
نه لزوماً. باز شدن سایت یک Reality است؛ فعال بودن DNS یک Reality دیگر؛ آماده بودن گواهی (TLS Certificate) مرحله‌ای دیگر؛ و Enforce HTTPS نیز مرحله‌ای جداست. این مراحل را با هم یکی ندان.

## ۲. Fact / Evidence / Unknown
- FACT: Website opened on the tested client. EVIDENCE: مرورگر آزمایش‌شده صفحه را با موفقیت بارگذاری کرد.
- FACT: GitHub reports DNS check successful. EVIDENCE: در تنظیمات GitHub Pages عبارت «DNS check successful» دیده می‌شود.
- FACT: Certificate provisioning/activation has progressed. EVIDENCE: فقط همان وضعیت دقیقی که GitHub نشان می‌دهد.
- UNKNOWN: آیا HTTPS enforcement آماده است یا نه، تا وقتی GitHub گزینه را فعال کند یا redirect مستقل verify شود.
قانون: Never convert UNKNOWN into FACT.

## ۳. چرا دو دستگاه ممکن است متفاوت دیده شوند؟
تفاوت clientها را Evidence بدان، نه فوراً خرابی سایت. علت‌های ممکن (Possible Causes، نه Fact): وضعیت مرورگر، cache، URL استفاده‌شده، یا وضعیت rollout. هرکدام باید بررسی شود.

## ۴. GitHub Pages Reality Flow
Repository → Settings → Pages. Custom Domain را ببین. وضعیت DNS را بخوان. وضعیت certificate را بخوان. وضعیت Enforce HTTPS را ببین. چیزی را بدون فهم تغییر نده. وقتی Enforce HTTPS آماده شد، آن را طبق مستندات رسمی GitHub فعال کن. بعد HTTP و HTTPS را جدا Reality-test کن.
Reality Note: طبق مستندات GitHub، پس از تنظیم custom domain ممکن است تا ۲۴ ساعت طول بکشد تا گزینهٔ Enforce HTTPS در دسترس قرار گیرد. بنابراین unavailable بودن موقت این گزینه به‌تنهایی اثبات نمی‌کند که DNS یا سایت خراب است.

## ۵. مهم‌ترین هشدار
وقتی چیزی pending است، از ترس شروع به تغییر تصادفی این موارد نکن: DNS، A records، CNAME، MX، Email records، Custom Domain.
یک مشکل HTTPS نباید با تغییرات بی‌دلیل تبدیل به مشکل Website + Email شود.

## ۶. Final Reality Test
- Test A: HTTP URL را باز کن.
- Test B: ببین آیا به HTTPS منتقل می‌شود.
- Test C: HTTPS URL را مستقیم باز کن.
- Test D: صفحهٔ درست باید ظاهر شود.
- Test E: لینک‌ها و فایل‌های دانلودی را بررسی کن.
- Test F: روی حداقل یک دستگاه دیگر نیز بررسی کن.
نتیجه: HTTP redirects to HTTPS + Correct website loads + No unexpected regression = HTTPS Reality PASS

## ۷. Failure Intelligence
| Observed Problem | Do Not Assume | Check |
|---|---|---|
| Not secure | Website is broken | HTTP or HTTPS? Certificate status? Enforce HTTPS status? |
| Enforce HTTPS unavailable | DNS is broken | GitHub certificate/provisioning status |
| Website works on one device differently from another | One device proves global Reality | URL, browser state/cache, HTTPS status, another independent test |

## ۸. Tina Principle
Success Message ≠ Correct Result
Website Live ≠ HTTPS Enforced
Certificate Active ≠ Redirect Verified
One Device Works ≠ Global Reality

## ۹. برای دانشجوی مبتدی
اگر در این مرحله گیج شدی، این به معنی ناتوان بودن تو نیست. Domain، DNS، certificate، HTTP و HTTPS سیستم‌های جدا اما متصل هستند. هدف این است که هر لایه را جدا مشاهده و آزمایش کنی. پیچیدگی را با تغییرات تصادفی بیشتر نکن.
Observe → Identify Layer → Check Evidence → Change One Thing → Test Reality

## ۱۰. Lab
وضعیت سایت خودت را ثبت کن:
- Website Live: PASS / FAIL / UNKNOWN
- DNS Check: PASS / FAIL / UNKNOWN
- Certificate: PASS / PENDING / FAIL / UNKNOWN
- Enforce HTTPS: ON / OFF / UNAVAILABLE / UNKNOWN
- HTTP → HTTPS Redirect: PASS / FAIL / NOT TESTED
- Final Reality: PASS / FAIL / UNKNOWN

## Sources
- GitHub Docs — "Securing your GitHub Pages site with HTTPS": https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https
- GitHub Docs — "Managing a custom domain for your GitHub Pages site": https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site
- GitHub Docs — "Troubleshooting custom domains and GitHub Pages": https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/troubleshooting-custom-domains-and-github-pages
رفتار GitHub فقط از مستندات رسمی GitHub خوانده شود؛ به providerهای دیگر تعمیم داده نشود.
