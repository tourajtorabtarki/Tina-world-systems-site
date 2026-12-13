<!-- Status: DRAFT / RED-TEAM REQUIRED | Level: Beginner | Language: English -->
# From an Abandoned Domain to a Live Learning Website
## Tina World Systems Education — The Real Story of Building the Tina Website

Touraj had already bought tinaworldsystems.com. The domain existed, but the web project had been set aside. Owning a domain did not mean having a website. Then we decided to really launch the site — and build student education from that same experience.
Every stage: Problem → Student Question → Simple Answer → What We Actually Did → Evidence → Reality Test → PASS/FAIL/UNKNOWN → Lesson

## Q1: I bought a domain. Why don't I have a website?
Problem: Domain exists, website does not. Simple Answer: A domain is only a name; DNS connects the name to a destination; hosting is where files live and are delivered from. No analogy is a technical definition.
What We Actually Did: Domain and email were at Porkbun; GitHub Pages was chosen for the site files.
Evidence: Before launch, the site did not open on the domain (Touraj's observation). Reality Test: open the domain in a browser. Result then: FAIL. Lesson: Domain ≠ Website.

## Q2: What is GitHub, and why did the site project go there?
A repository is a project folder with change history; source is the site's main files; a commit records one version of changes; push sends commits to GitHub; GitHub Pages publishes repository files as a static website.
What We Actually Did: The public repository tina-world-systems-site was created; index.html and CNAME were pushed (commit 6465636c). Lesson: Give the source one clear home first.

## Q3: If the file is on GitHub, is the site live?
No. Source Ready ≠ Website Live. Reality Test: open the public URL and see the correct page; a file existing in a repository is not enough.

## Q4–Q6: What is index.html? Why does the browser find the home page? HTML vs CSS vs JavaScript?
index.html is a common name for the home-page entry file of static sites. Exactly how a platform selects its entry file must be checked in that platform's documentation. HTML is structure, CSS is appearance and layout, JavaScript is the web's programming language for behavior and logic (in this course, focused on the browser).

## Q7–Q8: How does a repository become a website? What is Settings → Pages?
Enabling GitHub Pages makes GitHub publish the chosen branch's files. The Settings → Pages flow is specific to GitHub Pages; other providers may use different flows.
What We Actually Did: Touraj enabled Pages from the main branch. Evidence: his report plus independent observation of the live site.

## Q9: How do I connect tinaworldsystems.com to the GitHub site?
Keep Domain, DNS, GitHub Pages, and Custom Domain separate: the domain was registered/managed at Porkbun, DNS records point the way, GitHub Pages delivers files, Custom Domain is GitHub's setting for recognizing your name. Read details in official GitHub documentation.
What We Actually Did: Apex A records pointed to GitHub Pages and a www CNAME was set; email records were untouched. Reality Test: https://tinaworldsystems.com opened (200). Website delivery on the custom domain: PASS. This verdict does not prove Email health or HTTPS enforcement.

## Q10–Q13: What is DNS? A record? CNAME? Why isn't the result identical everywhere immediately?
DNS is a naming system that maps domain names to network resources; "address book" is only an analogy. An A record maps a name to an IPv4 address. A CNAME maps a name to another name. According to GitHub documentation, DNS changes can take up to 24 hours to propagate, so results may differ for a while.
Reality Note: Do not merge three timings: DNS propagation (GitHub Docs: up to 24 hours), HTTPS availability after custom-domain configuration (GitHub troubleshooting: up to an hour), and Enforce HTTPS option availability (GitHub Docs: up to 24 hours) are three different states and must be checked separately; they are not one timer.

## Q14: If the website has a problem, should I delete all DNS records?
NO. DNS may support independent services at the same time. Email and website are architecturally separate services. A/AAAA/CNAME/MX/SPF/DKIM/DMARC do not have identical roles. Never delete a record just because you don't know what it is.
## Q15: Why doesn't Website PASS prove Email health?
Website Works ≠ Email Works. Each has an independent Reality Test. In the Tina project, email health after the DNS change remains UNKNOWN until independently tested.

## Q16: GitHub said deployment succeeded. Done?
No. Build Success ≠ Correct Result. Test: URL, correct page, mobile, links, downloads, HTTPS, regression.

## Q17: Why was Education published separately first?
After the site launched, the building experience itself became education: Persian and English Student Guides, Quick References, and Education at its own path /education/web-basics/, with the Homepage untouched at first. Reason: reduce the regression surface; test the direct URL first, then integrate into the Homepage if PASS.

## Q18–Q19: The real PDF bug — if a file URL returns 200, is the file healthy?
The story without hiding the mistake: first it was reported that the PDFs returned HTTP 200, but a real Reality Test on iPhone showed the Correct Result was wrong. Root cause: the binary upload method was wrong, and files named like PDFs were not the correct binary result (base64 text had been stored).
No: HTTP 200 ≠ Correct File. Test: Content-Type, actual file format, size, hash, open/render, correct content. After the fix, all four files were downloaded from public URLs and their hashes matched the local versions. PASS.
Why did the human Reality Test matter? Because the success signal had hidden the Correct Result problem. Success ≠ Correct Result.

## Q20: Correct on computer means correct on mobile?
No. One Device Works ≠ Global Reality. Browser, viewport, cache, client state, and the URL used are Possible Causes, not Facts, unless you have Evidence.

## Q21: Why might Safari add (1) to a filename?
Project Observed Reality: download names sometimes carried a (1) suffix or showed a previous name, while hrefs, repository filenames, and public URLs were correct and no Content-Disposition existed. The exact browser cause is not proven from an authoritative source in this project: UNKNOWN. Lesson: filename, content, and server path are three separate observations; verify each separately.

## Q22: Why wasn't the Education link added to the Homepage immediately?
Staged publication: Education direct URL → Downloads → Mobile → Correct content → Regression check → Homepage link. Then Homepage → Education → Download ran as the Final Chain Test and PASSed.

## Q23–Q28: HTTPS
The PASSed HTTPS Reality lesson lives in this same path (lesson-https-reality-en.md) and is not duplicated here. Summary: Site Opens ≠ HTTPS Enforced; the certificate plays a role in authenticating the site; Enforce HTTPS is GitHub's option to redirect HTTP to HTTPS; according to official GitHub documentation, after configuring a custom domain it can take up to 24 hours before Enforce HTTPS becomes available; iPhone vs computer differences are Possible Causes, not Facts; real PASS means HTTP URL → Redirect → HTTPS → Correct site → No regression. Tina's final enforcement state is whatever current Reality indicates; UNKNOWN is never upgraded to PASS.

## Where Did We Start, Where Are We?
BEFORE: Domain owned; Website state not established / not live in the earlier documented state; Hosting architecture unresolved; GitHub publishing path not yet established in that earlier state; Education not published; HTTPS Reality not established.
NOW (only with Evidence): Website published; GitHub Pages connected; Custom domain connected; Homepage live; Education linked from Homepage; Persian Student Guide; English Student Guide; Persian Quick Reference; English Quick Reference; HTTPS Reality Lesson FA; HTTPS Reality Lesson EN; Mobile Reality tests performed; PDF delivery failure found through Reality Test and corrected; HTTPS enforcement final state remains whatever current Reality indicates — UNKNOWN is not upgraded to PASS.

## Tina Education Rule
Every Real Problem Can Become a Lesson — but only when: Observed Problem → Evidence → Diagnosis → Correction → Independent Reality Test → Lesson. If the Diagnosis is not proven, the Lesson keeps that part UNKNOWN.
