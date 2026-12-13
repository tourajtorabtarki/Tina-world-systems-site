# Modern Ways to Build and Publish a Website — A Beginner Student Guide

## 1. Start From Zero
- **Website**: a set of pages under one name. Like a house.
- **Web page**: one page of that house; one room.
- **Browser**: the program that shows pages; your window.
- **Domain**: the site's name, e.g. tinaworldsystems.com; the address.
- **DNS**: the internet's address book; it connects names to destinations.
- **Hosting**: where site files live and are delivered from; the building.
- **Server**: a computer that answers browser requests.
- **Repository**: your project folder with change history (Git).
- **Frontend**: what the user sees, running in the browser.
- **Backend**: server-side logic the user does not see.
- **Database**: organized storage for data.
Analogies help intuition; the technical definition is the first sentence.
Exercise: pick a site and name its domain and hosting separately.

## 2. The Basic Web Stack
HTML = structure. CSS = presentation/style. JavaScript = browser-side behavior.
Exercise: write an HTML heading, color it with CSS, add a JavaScript button.

## 3. Static vs Dynamic
Static sites are ready-made files: portfolios, résumés, simple company sites, documentation, landing pages.
You need a backend for login, private per-user data, database operations, server-side secrets, or a custom API.
Not absolute: many interactions work with browser JavaScript and no backend.
Exercise: classify examples as static-enough or backend-needed, with reasons.

## 4. Ways to Publish
- **GitHub Pages**: static hosting from a repository; great for coding students; no server management; custom domain yes; backend no.
- **Static/edge platforms** (e.g. Cloudflare Pages, Netlify, Vercel): Git-connected publishing with CDN and managed TLS; some add functions.
- **Website builders** (e.g. WordPress.com, Wix): no code; fast start, less control.
- **Traditional shared hosting**: panel-based hosting for classic sites.
- **VPS**: your own virtual server; full control, but patching and security are yours.
- **Serverless/full-stack platforms**: frontend, functions, and managed database together.
- **Local only**: on your computer; for learning, not publishing.
Do not choose a method that cannot meet your need: Pages cannot do login/database; a VPS is overkill for one page.

## 5. Decision Tree
One simple page? Static hosting. Learning to code? GitHub Pages or a static platform.
Login/database? Backend or managed service. Learning server administration? A practice VPS.
No coding at all? A website builder.

## 6. Real Case Study — Tina World Systems
Domain tinaworldsystems.com and company email are at Porkbun; source is in a GitHub repository; static hosting is GitHub Pages; HTTPS came from the platform's TLS workflow; contact email is touraj@tinaworldsystems.com.
Lesson: domain, email, source, and hosting are four separate things; one company need not control them all.

## 7. Behind the Scenes
Student writes website → Source repository → Hosting platform → DNS → Domain → Browser.
HTTPS means the browser-to-hosting connection is encrypted and authenticated (TLS).

## 8. Lab — Publish Your First Static Website
1) Create a public repository. 2) Add index.html with a heading. 3) In Settings → Pages, enable publishing from the main branch. 4) Open the published URL. 5) Custom domain is an optional advanced step.
Never put a password or secret in source.

## 9. Alternative Paths
No-Code Beginner: start with a builder. Static Coding Beginner: HTML/CSS/JS + Pages.
Managed/Serverless Beginner: after static, try a small API with a function.
Traditional Server Student: Linux and server administration on a practice VPS.

## 10. Serverless Without Marketing
Serverless does not mean no servers exist. It means you do not directly manage the underlying server; exact responsibilities depend on the provider.

## 11. Things Beginners Must Not Do
No passwords or API keys in GitHub; no database password in frontend JavaScript; do not publish personal documents; do not delete DNS records you do not understand; never wipe MX/email records while changing website DNS; do not ignore HTTP warnings; a success message is not Reality.

## 12. Reality Test for Students
Source Ready ≠ Website Live. Website Live ≠ HTTPS Working. HTTPS Working ≠ Backend Secure. Build Success ≠ Correct Result.
Check: URL opens? Content correct? HTTPS healthy? Mobile display right? Links work? Nothing secret public? Previous services (like email) still alive?

## 13. Common Failures
- 404: Pages off, wrong branch, or missing entry file → verify settings; do not assume the site is broken.
- DNS not resolved: wrong record or propagation → wait and verify; do not assume the domain is lost.
- TLS pending: certificate being issued → wait; do not assume DNS is broken.
- Broken image/CSS: wrong file path → check paths.
- Exposed secret: rotate it immediately; deleting from the repo is not enough.

## 14. What Changed?
You no longer must manage a server first: Git-connected deployment, static hosting/CDN, managed TLS, preview deployments, serverless functions, managed databases and authentication, object storage, and managed CI/CD all exist. Tools, not magic.

## 15. When a Real Server Still Makes Sense
Learning Linux/server administration, long-running processes, specialized runtimes, persistent control, or when managed/serverless constraints do not fit.

## 16. Comparison Table
| Method | Difficulty | Coding | Server Mgmt | Good For | Backend | Custom Domain | Limitation |
|---|---|---|---|---|---|---|---|
| GitHub Pages | Low | Yes | No | Static sites | No | Yes | Static only |
| Static/edge platform | Low | Yes | No | Site + light functions | Limited | Yes | Platform limits |
| Website builder | Very low | No | No | Fast start | Limited | Yes | Less control |
| Shared hosting | Medium | Sometimes | Little | Classic sites | Yes | Yes | Less flexible |
| VPS | High | Yes | Yes | Full control | Yes | Yes | You maintain it |
| Serverless platform | Medium | Yes | No | Modern apps | Yes | Yes | Provider dependence |

## 17. Glossary
HTML page structure; CSS appearance; JavaScript browser behavior; Domain site name; DNS address book; Hosting where files live; Server answers requests; Static ready-made files; Dynamic built from live data; Frontend user side; Backend server side; API program contract; Database data storage; Repository project with history; Git history tool; GitHub repository host; CDN delivery near users; TLS connection encryption; HTTPS secure web; Deployment publishing; CI/CD automated build and release; Serverless running without managing servers; Function small event-run code; Object Storage file storage; Authentication proving identity; Secret a key or password; Environment Variable config outside code.

## 18. Learning Path
Level 0 how the web works; 1 HTML; 2 CSS; 3 JavaScript; 4 Git + repository; 5 publish static; 6 domain + DNS + HTTPS; 7 API basics; 8 database and authentication; 9 serverless vs traditional server; 10 a small full-stack project.
You do not need all levels to publish your first site.

## Sources
MDN Web Docs (developer.mozilla.org), GitHub Docs (docs.github.com), official platform documentation.
