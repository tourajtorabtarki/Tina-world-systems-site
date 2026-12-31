# Tina Accents of the World — v2.0.1

**Tina World Systems Corporation** — Tina Accent Profile v2.0.1

73 world accents with pronunciation rules, native-script examples, sentence
melody and local lexicon. Three core profiles (Tehran Persian, Kabul Dari,
Dushanbe Tajik) carry 20 test sentences each; the rest are starter profiles
awaiting native-speaker judging.

## Fixed in 2.0.1

- `fa-IR-south` now resolves to Bandar Abbasi Persian, not Khuzestani Arabic.
- Duplicate Kabul Dari / Dushanbe Tajik rules merged.
- Hebrew example IPA masculine-consistent: שלומך [ʃlomˈxa]; Ukrainian Привіт [prɪˈʋʲit].
- Real New York English profile added (73 accents total).
- Schema: a `core` accent without 20 test sentences is rejected (if/then).
- `validate_pack.py` ships beside the pack: duplicate ids/aliases,
  accent_count match, duplicate lexicon headwords/rules, hash recompute.

## Honest note

No digital signature yet — the hash is tamper-evidence only. Before public
release Tina must sign with its private key. These are pronunciation rules,
not recordings of people. A person's voice only with their own permission.

Free to use with attribution to Tina World Systems Corporation.
