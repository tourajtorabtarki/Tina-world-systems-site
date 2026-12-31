#!/usr/bin/env python3
"""Tina Accent Profile pack validator (beside the JSON Schema).
Schema alone cannot check cross-entry rules; this script does:
duplicate ids, alias collisions, accent_count match, duplicate lexicon
headwords, duplicate rules, unique colours/examples, core test sentences,
BCP 47 private-use subtag length, and content hash recompute.
Usage: python3 validate_pack.py tina-accents-full-pack-v2.0.2.json [schema.json]
Exit 0 = PASS, 1 = FAIL.
"""
import json, hashlib, re, sys, collections

def headword(entry):
    return re.split(r"[=/]", entry)[0].strip().lower()

def main():
    pack_path = sys.argv[1]
    schema_path = sys.argv[2] if len(sys.argv) > 2 else None
    pack = json.load(open(pack_path, encoding="utf-8"))
    errors = []

    # schema validation if jsonschema available and schema given/embedded
    schema = None
    if schema_path:
        schema = json.load(open(schema_path, encoding="utf-8"))
    elif isinstance(pack.get("content", {}).get("json_schema"), dict):
        schema = pack["content"]["json_schema"]
    if schema is not None:
        try:
            import jsonschema
            v = jsonschema.Draft202012Validator(schema)
            for e in sorted(v.iter_errors(pack), key=lambda e: list(e.path)):
                errors.append(f"schema: {list(e.path)} {e.message}")
        except ImportError:
            print("NOTE: jsonschema not installed, schema check skipped")

    content = pack.get("content", {})
    accents = content.get("accents", [])

    # accent_count match
    if content.get("accent_count") != len(accents):
        errors.append(f"accent_count {content.get('accent_count')} != actual {len(accents)}")

    # duplicate ids + alias collisions
    ids = [a.get("id") for a in accents]
    for i, n in collections.Counter(ids).items():
        if n > 1:
            errors.append(f"duplicate id: {i} x{n}")
    owner = {}
    for a in accents:
        for alias in a.get("aliases", []):
            if alias in ids and alias != a.get("id"):
                errors.append(f"alias {alias} of {a.get('id')} collides with another accent id")
            if alias in owner and owner[alias] != a.get("id"):
                errors.append(f"alias {alias} claimed by both {owner[alias]} and {a.get('id')}")
            owner[alias] = a.get("id")

    # BCP 47 private-use subtags <= 8 chars
    for a in accents:
        for sub in a.get("id", "").split("-x-", 1)[-1].split("-"):
            if len(sub) > 8:
                errors.append(f"{a.get('id')}: subtag '{sub}' longer than 8 chars")

    # unique colours / examples / names
    for field, key in [("color", lambda a: a.get("color", "").upper()),
                       ("example", lambda a: a.get("example", {}).get("native_script")),
                       ("name_en", lambda a: a.get("name_en"))]:
        seen = {}
        for a in accents:
            v = key(a)
            if v in seen:
                errors.append(f"duplicate {field}: {v} in {seen[v]} and {a.get('id')}")
            seen[v] = a.get("id")

    # per-accent: duplicate rules, duplicate lexicon headwords, core sentences
    for a in accents:
        rules = [r.strip() for r in a.get("rules", [])]
        for r, n in collections.Counter(rules).items():
            if n > 1:
                errors.append(f"{a.get('id')}: duplicate rule: {r[:60]}")
        heads = [headword(e) for e in a.get("lexicon", [])]
        for h, n in collections.Counter(heads).items():
            if n > 1:
                errors.append(f"{a.get('id')}: duplicate lexicon headword: {h} x{n}")
        if a.get("maturity") == "core" and len(a.get("test_sentences", [])) < 20:
            errors.append(f"{a.get('id')}: core profile with only {len(a.get('test_sentences', []))} test sentences (<20)")

    # regression checks from Claude's v2.0.1 review (fixed in 2.0.2):
    # no Persian [ɒ] in Arabic IPA fields; Taipei IPA differs from Beijing
    by_id = {a.get("id"): a for a in accents}
    for a in accents:
        if a.get("id", "").startswith("ar-"):
            for field, val in [("ipa", a.get("ipa", "")),
                               ("example.ipa", a.get("example", {}).get("ipa", ""))]:
                if "ɒ" in val:
                    errors.append(f"{a.get('id')}: Persian [ɒ] in Arabic {field}: {val}")
    bj, tp = by_id.get("zh-CN-x-beijing"), by_id.get("zh-TW-x-taipei")
    if bj and tp and bj.get("ipa") == tp.get("ipa"):
        errors.append("Taipei Mandarin IPA identical to Beijing (retroflex not differentiated)")

    # hash recompute
    sig = pack.get("_signature", {})
    recomputed = hashlib.sha256(
        json.dumps(content, ensure_ascii=False, sort_keys=True, indent=2).encode("utf-8")
    ).hexdigest()
    if sig.get("sha256_of_content") != recomputed:
        errors.append(f"hash mismatch: signature {sig.get('sha256_of_content')} != recomputed {recomputed}")

    if errors:
        print(f"FAIL ({len(errors)} errors)")
        for e in errors:
            print(" -", e)
        return 1
    print(f"PASS: {len(accents)} accents, accent_count match, no duplicate ids/aliases/colours/examples, "
          f"no duplicate rules or lexicon headwords, core test sentences OK, hash OK ({recomputed[:16]}...)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
