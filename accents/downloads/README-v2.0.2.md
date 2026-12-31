# Tina Accents of the World — v2.0.2

**Tina World Systems Corporation** — Tina Accent Profile v2.0.2

73 world accents with pronunciation rules, native-script examples, sentence
melody and local lexicon. Three core profiles (Tehran Persian, Kabul Dari,
Dushanbe Tajik) carry 20 test sentences each; the rest are starter profiles
awaiting native-speaker judging.

## Fixed in 2.0.2 (Claude's review of 2.0.1)

- Arabic long-a IPA corrected in all six Arabic accents: Persian [ɒː] removed.
  Cairo شاي [ʃæːj], Riyadh السلام [əs.sæˈlæːm], Beirut [æː], Baghdad and
  Khuzestani open [aː], Moroccan Darija أتاي [æˈtæːj]. Each Arabic profile now
  states its long-a value as a rule.
- Duplicate rules merged across all 73 accents: a Persian rule and its English
  twin are now one bilingual rule; near-duplicate Persian rules merged too
  (Khujand шумо, Cairo ج/ق/إزيك, and the rest). No rule content dropped.
- Schema rules minimum lowered 5 → 3, because merged starter profiles honestly
  carry 3–4 bilingual rules instead of 5–6 half-duplicated ones.
- Taipei Mandarin differentiated from Beijing: casual merged retroflex
  茶 [tsʰa˧˥] vs Beijing [ʈʂʰɑ˧˥], careful-speech mild retroflex noted.
  Maturity stays starter; native judging pending.
- Lexicon duplicate headwords cleaned (Indian English, Qomi Persian).
- IDs, colours and names unchanged; core profiles untouched.
- `validate_pack.py` now also rejects Persian [ɒ] in Arabic IPA fields and a
  Taipei IPA identical to Beijing.

## Honest note

Public draft. No digital signature yet — the hash is tamper-evidence only.
Before any standard claim Tina must sign with its private key and publish the
public key. These are pronunciation rules, not recordings of people. A person's
voice only with their own permission.

Free to use with attribution to Tina World Systems Corporation.
