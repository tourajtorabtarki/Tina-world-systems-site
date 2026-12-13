<!-- Edition: University Edition v1.0 | Level: Beginner | Language: English | Status: Release Candidate -->
# Tina World Systems Education
## Modern Ways to Build and Publish a Website
### A Beginner's Guide for Students
### University Edition v1.0 — Level: Beginner
Prepared by Tina World Systems Education — Educational Guide
An independent educational guide; no accreditation or university endorsement is claimed.

## What This Guide Teaches
What the web is, telling domain, DNS, and hosting apart, introductory HTML, CSS, and JavaScript, static versus dynamic, when a backend is needed, modern publishing methods, publishing your first real site, verifying its Reality, basic security and secrets, and choosing your next learning path.
Every chapter follows: Learn → Try → Observe → Explain

## What This Guide Does Not Teach
Complete production security, advanced backend engineering, professional DevOps, database administration, and penetration testing. This is an introduction.

## Chapter 1: What the Web Is Made Of
Concept: A website is a set of pages under one name. The domain is the site's name; DNS connects names to destinations; hosting is where files live and are delivered from; a server answers browser requests; a repository is your project with change history; the frontend runs in the browser, the backend is server-side logic; a database stores data in an organized way. Analogies are only for intuition, not technical definitions.
Example: A site's domain name is not where its files live.
Reality Note: Owning a domain does not mean a site exists; verify the page actually opens.
Try It: For a site you know, name its domain and hosting separately.
Check Yourself: What does DNS do?

## Chapter 2: HTML, CSS, JavaScript
Concept: HTML is page structure; CSS is presentation and layout; JavaScript is the web's programming language for behavior, logic, and interaction — in this guide we focus on running it in the browser.
Example: A heading in HTML, its color in CSS, a button's reaction in JavaScript.
Reality Note: JavaScript is not only "changing the page"; program logic is written in it too.
Try It: Write a heading, style it, add an interactive button.
Check Yourself: What role does each language play?

## Chapter 3: Static vs Dynamic
Concept: Static sites are ready-made files: portfolios, résumés, simple company sites, documentation. Many capabilities — login, private data, databases, confidential logic — need a backend or a suitable managed service, not necessarily a backend you run yourself.
Example: A company intro page is fine as static; a user panel needs backend or managed capability.
Reality Note: Many interactions work with browser JavaScript and no backend.
Try It: Classify three examples: static, backend, or managed service.
Check Yourself: Why must secrets never live in the frontend?

## Chapter 4: Modern Ways to Publish
Concept: Static hosting serves ready files; Git-connected hosting publishes on push; website builders are low-code/no-code with capability that varies by tool and need; shared hosting is classic shared space; a VPS is your own virtual server; serverless and edge platforms run code without you managing servers directly, and their backend capability depends on platform; managed backend services provide ready authentication and databases. Provider names are examples, not advertising.
Example: GitHub Pages is static hosting from a repository.
Reality Note: Read each provider's official documentation; a provider claim is not your fact until tested.
Try It: Choose a method for your project and justify it in two sentences.
Check Yourself: Which method requires managing a server?

## Chapter 5: Choose the Least Complex Architecture
Concept: Use the simplest architecture that satisfies the real requirement. Complexity is not a trophy.
Example: Simple portfolio → Static. Simple company site → Static. Login + private data → Managed/backend capability. Long specialized processing → a suitable backend/server runtime may be needed.
Reality Note: More complex architecture means more failure and maintenance, without real benefit.
Try It: Pick the simplest architecture for three scenarios.
Check Yourself: Why is a VPS a poor choice for one simple page?

## Chapter 6: Serverless ≠ No Servers
Concept: Servers still exist. The difference is the developer does not necessarily provision, patch, and scale them directly.
Example: A small function executed on provider infrastructure per request.
Reality Note: "No servers" is marketing; exact responsibilities live in provider documentation.
Try It: Explain "no servers exist" versus "I do not manage servers."
Check Yourself: What remains yours in serverless? (Code, data, contracts.)

## Chapter 7: Real Case Study — Tina World Systems
Concept: Independent parts were connected: domain, DNS, and email with one provider; repository and static hosting with GitHub; a custom domain; TLS/HTTPS from the hosting platform. Email and the website are architecturally separate services, and the health of each should be Reality-tested independently.
Example and lesson: Changing website DNS must not blindly break email DNS records such as MX.
Reality Note: Website success and email health are verified separately.
Try It: List the seven parts of this architecture.
Check Yourself: Why is deleting an MX record dangerous?

## Chapter 8: Behind the Scenes and HTTPS
Concept: Student writes → Repository → Hosting publishes. User types the domain → Browser asks DNS → Hosting delivers the page. HTTPS uses TLS for secure communication, and the certificate plays a role in authenticating the site.
Example: The padlock in the browser marks this connection.
Reality Note: Healthy HTTPS means a secure connection, not necessarily a secure backend.
Try It: Explain the chain in four steps in your own words.
Check Yourself: What role does the certificate play?

## Chapter 9: Lab — Publish Your First Website
Do: Create a public repository. Why: Source and history need one clear home.
Do: Create index.html with a heading. Why: It is the site's entry page.
Do: For this GitHub Pages lab, enable publishing from the main branch in Settings → Pages. Other hosting providers use different setup flows. Why: Files must travel from repository to hosting.
Do: Open the published URL. Why: A success message is not enough; observe Reality.
Do (optional advanced): Custom domain via DNS. Why: Your own name on the site; do not touch email records.
Final Reality Test: URL opens? Correct content? Mobile works? HTTPS status? No secrets exposed?
Check Yourself: If the URL does not open, what do you check first?

## Chapter 10: Security and Secrets
Concept: No passwords or API keys in a public repository; no database password in JavaScript; do not publish personal documents; do not delete DNS records you do not understand; do not ignore HTTP warnings.
Example: A public repository means everyone can read the files; an exposed secret must be rotated — deleting it from the repo is not enough.
Reality Note: A success message is not Reality.
Try It: Pick three rules and write the consequence of breaking each.
Check Yourself: Why is deleting an exposed secret not enough?

## Chapter 11: Student Reality Test
Concept: Source Ready ≠ Website Live; Website Live ≠ HTTPS Working; HTTPS Working ≠ Backend Secure; Build Success ≠ Correct Result.
Example: The site opens but HTTPS is broken — not a PASS yet.
Try It: Run the checklist on your site: URL, content, HTTPS, mobile, links, no secrets, previous services alive.
Check Yourself: Recite the four inequalities.

## Chapter 12: Failure Intelligence — Troubleshooting
Model: Observed Problem → Known Evidence → Possible Causes → What to Check → What Not to Assume.
- 404: Pages off, wrong branch, missing entry file → check publishing settings; do not assume the site is destroyed.
- DNS failure: Verify the DNS configuration and check propagation status; do not assume the domain is lost.
- TLS pending: Certificate being issued → wait; do not assume DNS is broken.
- Broken CSS/image: Wrong file path → check paths.
- Wrong branch/source: Publishing from the wrong place → compare settings with the repository.
- Exposed secret: Rotate immediately; do not assume deletion suffices.
- Email failure after DNS change: MX records damaged → restore email records; do not assume the website is at fault.
Try It (Break/Fix): In a practice setting, break an image path on purpose, find the cause, fix it.
Check Yourself: Name three possible causes of a 404.

## Chapter 13: Comparison Table
| Method | Difficulty | Coding | Server Mgmt | Good For | Backend | Custom Domain | Limitation |
|---|---|---|---|---|---|---|---|
| Static hosting | Low | Yes | No | Static sites | No | Yes | Static only |
| Static/Edge platform | Low | Yes | No | Site + light functions | Depends on platform | Yes | Platform limits |
| Website builder | Very low | Low/no-code | No | Fast start | Limited | Yes | Less control |
| Shared hosting | Medium | Sometimes | Little | Classic sites | Yes | Yes | Less flexible |
| VPS | High | Yes | Yes | Full control | Yes | Yes | You maintain it |
| Serverless platform | Medium | Yes | No | Modern apps | Yes | Yes | Provider dependence |
Try It (Compare): Compare two rows for your project.

## Chapter 14: Glossary and Learning Path
HTML structure; CSS appearance; JavaScript web programming language; Domain site name; DNS: a naming system that maps domain names to network resources such as IP addresses ("address book" is only an analogy); Hosting where files live; Server answers requests; Static ready-made files; Dynamic: content or behavior that can change at runtime based on data, users, requests, or program logic; Frontend user side; Backend server side; API program contract; Database data storage; Repository project with history; Git history tool; CDN delivery near users; TLS: a protocol used to secure network communication through encryption, integrity protection, and authentication; HTTPS secure web; Deployment publishing; CI/CD automated build and release; Serverless running without directly managing servers; Function small event-run code; Object Storage file storage; Authentication proving identity; Secret a key or password; Environment Variable config outside code.
Path: Level 0 how the web works; 1 HTML; 2 CSS; 3 JavaScript; 4 Git; 5 publish static; 6 domain, DNS, HTTPS; 7 API; 8 database and authentication; 9 serverless vs traditional server; 10 a small full-stack project.
Try It: Write your current level and next step.

## Final Project: Build and Publish Your First Website
Choose one: Portfolio, Class Project, Résumé, or Simple Organization Page.
Build one page, place it in a repository, publish it, deliver the URL, run the Reality checklist, explain the architecture in one paragraph, and say what would change if a database were needed one day.

## Final Student Checklist
You should be able to explain: What is a domain? What is DNS? What is hosting? How do frontend and backend differ? How do static and dynamic differ? Why must secrets never sit in a public repository? And how do you verify your site's Reality yourself?

## Sources
- MDN Web Docs — "How the Web works": https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works
- MDN Web Docs — HTML/CSS/JavaScript basics: https://developer.mozilla.org/en-US/docs/Learn_web_development
- GitHub Docs — "About GitHub Pages": https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages
- GitHub Docs — "Creating a GitHub Pages site": https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
- GitHub Docs — "Managing a custom domain for your GitHub Pages site": https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site
- GitHub Docs — "Securing your GitHub Pages site with HTTPS": https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https
Variable provider capabilities must be read in that provider's official documentation; prices and limits are intentionally omitted.
