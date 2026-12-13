<!-- Status: DRAFT / RED-TEAM REQUIRED -->
# Evidence Register — Tina Live Web Journey
Tina Observation = Project Evidence. GitHub Behavior = Official GitHub Documentation. Hypothesis = Hypothesis. Unknown = UNKNOWN.
- Domain owned before launch; site not live in earlier documented state — Touraj observation (DNS_PROBE_FINISHED_NXDOMAIN reported Dec 12, 2026).
- Site source pushed: commit 6465636cd0085086fe839abe9110bf08d63d7d0f — file inventory inspected directly via GitHub get_commit: files added were CNAME (1 addition) and index.html (46 additions); commit message "Tina World Systems Corporation official website v0.1".
- Pages enabled + DNS A/CNAME set by Touraj; email records untouched — Touraj report Dec 12, 2026 18:23 PST.
- https://tinaworldsystems.com 200 with correct title; www 301 to apex — independent curl observation Dec 12, 2026.
- Student guides FA/EN CONTENT PASS after Final Copilot Red-Team minor edits — commits 973668e4 (FA), 541c284e (EN).
- Education staged publication PASS unlinked — landing commit f75934cf; four PDFs initially double-base64 text (root cause proven by file header JVBERi), corrected commit cca708f7; public downloads hash-matched local files.
- Download filename (1)/stale name observed on iPhone; hrefs/URLs/headers verified correct, no Content-Disposition — server PASS / client cache pending; exact browser cause UNKNOWN.
- Homepage Education integration PASS — commit eb8529d1; chain Homepage → Education → four downloads verified 200.
- HTTPS Reality Lesson FA/EN CONTENT PASS — commit 7e246c25 (24-hour GitHub documentation note added).
- Email health after DNS change: UNKNOWN (no independent inbound/outbound test recorded).
- Enforce HTTPS final state: UNKNOWN until independently verified redirect.
