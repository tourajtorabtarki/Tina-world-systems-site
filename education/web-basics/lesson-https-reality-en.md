<!-- Edition: University Edition v1.0 | Level: Beginner | Language: English | Status: Release Candidate -->
# Tina World Systems Education
## When the Website Works but HTTPS Is Not Ready Yet
Level: Beginner — Educational Guide

Teaching principle: "Site Opens" ≠ "HTTPS Is Enforced"

These are separate stages:
Domain → DNS → Hosting → Website Live → DNS Check → TLS Certificate → HTTPS Available → Enforce HTTPS → HTTP Redirects to HTTPS → Final Reality Test

## 1. A Simple Story
A student publishes a website. It opens on their phone, but on a computer the browser shows "Not secure." The student thinks the site is broken.
Not necessarily. The site opening is one Reality; DNS working is another; the TLS certificate being ready is another stage; Enforce HTTPS is yet another. Do not merge these stages into one.

## 2. Fact / Evidence / Unknown
- FACT: The website opened on the tested client. EVIDENCE: The tested browser successfully loaded the page.
- FACT: GitHub reports DNS check successful. EVIDENCE: GitHub Pages Settings shows "DNS check successful."
- FACT: Certificate provisioning/activation has progressed. EVIDENCE: Use only the exact status shown by GitHub.
- UNKNOWN: Whether HTTPS enforcement is ready, until GitHub makes the option available or the redirect is independently verified.
Rule: Never convert UNKNOWN into FACT.

## 3. Why Might Two Devices Look Different?
Treat a difference between clients as Evidence, not immediate proof the site is broken. Possible Causes (not Facts): browser state, cache, the URL used, or rollout status. Each must be checked.

## 4. GitHub Pages Reality Flow
Repository → Settings → Pages. Look at the Custom Domain. Read the DNS status. Read the certificate status. Look at the Enforce HTTPS status. Change nothing you do not understand. When Enforce HTTPS becomes available, enable it following official GitHub documentation. Then Reality-test HTTP and HTTPS separately.
Reality Note: According to GitHub documentation, after configuring a custom domain it can take up to 24 hours before the Enforce HTTPS option becomes available. Temporary unavailability of this option alone does not prove that DNS or the website is broken.

## 5. The Most Important Warning
While something is pending, do not start randomly changing: DNS, A records, CNAME, MX, Email records, Custom Domain.
An HTTPS problem must not become a Website + Email problem through needless changes.

## 6. Final Reality Test
- Test A: Open the HTTP URL.
- Test B: See whether it redirects to HTTPS.
- Test C: Open the HTTPS URL directly.
- Test D: The correct page must appear.
- Test E: Check links and downloadable files.
- Test F: Check on at least one other device.
Result: HTTP redirects to HTTPS + Correct website loads + No unexpected regression = HTTPS Reality PASS

## 7. Failure Intelligence
| Observed Problem | Do Not Assume | Check |
|---|---|---|
| Not secure | Website is broken | HTTP or HTTPS? Certificate status? Enforce HTTPS status? |
| Enforce HTTPS unavailable | DNS is broken | GitHub certificate/provisioning status |
| Website works on one device differently from another | One device proves global Reality | URL, browser state/cache, HTTPS status, another independent test |

## 8. Tina Principle
Success Message ≠ Correct Result
Website Live ≠ HTTPS Enforced
Certificate Active ≠ Redirect Verified
One Device Works ≠ Global Reality

## 9. For the Beginner
If you feel confused at this stage, it does not mean you are incapable. Domain, DNS, certificate, HTTP, and HTTPS are separate but connected systems. The goal is to observe and test each layer separately. Do not add complexity with random changes.
Observe → Identify Layer → Check Evidence → Change One Thing → Test Reality

## 10. Lab
Record your own site's status:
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
GitHub behavior must be read only in official GitHub documentation; do not generalize it to other providers.
