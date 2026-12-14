#!/usr/bin/env python3
"""Rank video types and build a candidate skill chain for a video brief.

Reads ../references/skill-registry.json and ../references/routing.json.
The ranking is a starting point; the manager confirms it against the brief.

Usage:
  python3 select_skills.py --brief "Make a 30 s launch ad for my app" --attachments logo.png script.docx
  python3 select_skills.py --brief-file brief.txt --check-installed
  python3 select_skills.py --validate
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REF = HERE.parent / "references"

ATTACHMENT_SIGNALS = {
    # extension or name fragment -> (skills to add, video-type hint)
    (".csv", ".xlsx", ".xls", ".json"): (["animated-chart"], "Animated infographic / data chart"),
    (".pptx", ".key", ".odp"): (["slideshow", "hyperframes"], "Presentation slides (video)"),
    (".mp4", ".mov", ".webm", ".mkv"): (["reference-to-motion", "video-keyframes"], None),
    (".srt", ".vtt"): (["remotion-captions"], None),
    (".mp3", ".wav", ".m4a", ".aac"): (["media-use"], None),
    (".fig", "figma.com"): (["figma"], None),
    ("flyer",): (["flyer-animator"], "Flyer animation"),
    ("poster",): (["loop-cover"], "Motion poster"),
    ("logo", "brand", "styleguide", "style-guide", "guidelines"): (["brand-intake"], None),
    ("pitch", "investor"): (["slideshow"], "Pitch deck video"),
}

DEFAULT_SKILL_DIRS = [
    "~/.claude/skills",
    "./.claude/skills",
    "~/.agents/skills",
    "./.agents/skills",
    "~/.codex/skills",
]


def load():
    reg = json.loads((REF / "skill-registry.json").read_text(encoding="utf-8"))
    rt = json.loads((REF / "routing.json").read_text(encoding="utf-8"))
    return reg, rt


def norm(text):
    return re.sub(r"\s+", " ", text.lower())


def keyword_hit(text, kw):
    return re.search(r"(?<![a-z0-9])" + re.escape(kw.lower()) + r"(?![a-z0-9])", text) is not None


def score_routes(text, attachments, rt):
    scores = []
    for route in rt["routes"]:
        hits = [k for k in route["keywords"] if keyword_hit(text, k)]
        score = sum(1 + len(k.split()) for k in hits)
        scores.append((score, route, hits))
    for att in attachments:
        a = att.lower()
        for keys, (_, hint) in ATTACHMENT_SIGNALS.items():
            if hint and any(k in a for k in keys):
                for i, (s, r, h) in enumerate(scores):
                    if r["type"] == hint:
                        scores[i] = (s + 2, r, h + [f"attachment:{att}"])
    scores.sort(key=lambda x: -x[0])
    return scores


def trigger_matches(text, reg):
    words = set(re.findall(r"[a-z0-9]+", text))
    stop = {"a", "an", "the", "my", "me", "this", "for", "of", "to", "and", "in", "on", "with", "make", "about", "video", "our", "these", "into", "from", "like", "some"}
    out = []
    for s in reg["skills"]:
        best = 0.0
        for t in s["triggers"]:
            tw = set(re.findall(r"[a-z0-9]+", t.lower())) - stop
            if tw:
                best = max(best, len(tw & words) / len(tw))
        if best >= 0.5:
            out.append((round(best, 2), s["skill"]))
    return sorted(out, reverse=True)


def installed_skills(extra_dirs):
    found = set()
    for d in DEFAULT_SKILL_DIRS + list(extra_dirs):
        p = Path(os.path.expanduser(d))
        if p.is_dir():
            for child in p.rglob("SKILL.md"):
                found.add(child.parent.name)
                try:
                    head = child.read_text(encoding="utf-8", errors="ignore")[:600]
                    m = re.search(r"^name:\s*['\"]?([^'\"\n]+)", head, re.M)
                    if m:
                        found.add(m.group(1).strip())
                except OSError:
                    pass
    return found


def build(args):
    reg, rt = load()
    by_name = {s["skill"]: s for s in reg["skills"]}
    brief = args.brief or ""
    if args.brief_file:
        brief += "\n" + Path(args.brief_file).read_text(encoding="utf-8", errors="ignore")
    text = norm(brief + " " + " ".join(args.attachments))
    ranked = score_routes(text, args.attachments, rt)
    top_score, top, hits = ranked[0]
    result = {"video_type_candidates": [], "chain": [], "specials": [], "trigger_matches": [], "warnings": []}
    for s, r, h in ranked[:3]:
        if s > 0:
            result["video_type_candidates"].append({"type": r["type"], "score": s, "evidence": h})
    if top_score == 0:
        result["warnings"].append("No video type matched. Ask the user for the video type before choosing skills.")
    else:
        chain = []
        for stage, names in (("intake/support", top["required"]), ("primary", [top["primary"]]), ("delivery", top["delivery"])):
            for n in names:
                if n not in [c["skill"] for c in chain]:
                    chain.append({"stage": stage, "skill": n, "slash": by_name.get(n, {}).get("slash", "/" + n)})
        for att in args.attachments:
            a = att.lower()
            for keys, (skills, _) in ATTACHMENT_SIGNALS.items():
                if any(k in a for k in keys):
                    for n in skills:
                        if n not in [c["skill"] for c in chain]:
                            chain.append({"stage": f"attachment:{att}", "skill": n, "slash": by_name.get(n, {}).get("slash", "/" + n)})
        result["chain"] = chain
        result["optional"] = top["optional"]
        result["engine"] = top["engine"]
        if top.get("gap"):
            result["warnings"].append("Known gap: " + top["gap"])
    for sp in rt["specials"]:
        if any(keyword_hit(text, k) for k in sp.get("keywords", [])):
            result["specials"].append(sp)
    result["trigger_matches"] = [{"skill": n, "overlap": o} for o, n in trigger_matches(text, reg)]
    names = [c["skill"] for c in result["chain"]]
    for n in names:
        deps = by_name.get(n, {}).get("dependencies", [])
        if deps:
            result["warnings"].append(f"{n}: check {', '.join(deps)} (see references/dependencies.md)")
    if args.check_installed:
        have = installed_skills(args.skills_dir)
        if not have:
            result["warnings"].append("No skill folders found to scan; pass --skills-dir.")
        else:
            missing = [n for n in names if n not in have]
            result["missing_locally"] = missing
            if missing:
                result["warnings"].append("Not found locally: " + ", ".join(missing) + ". Run the gap check (find-skills) or the fallback.")
    return result


def validate():
    reg, rt = load()
    names = {s["skill"] for s in reg["skills"]}
    errors = []
    if len(names) != len(reg["skills"]):
        errors.append("Duplicate skill names in skill-registry.json")
    if reg.get("unique_skills") != len(names):
        errors.append(f"unique_skills={reg.get('unique_skills')} but {len(names)} skills listed")
    roles = {"intake", "producer", "engine", "effects", "media", "delivery", "utility"}
    for s in reg["skills"]:
        if s.get("role") not in roles:
            errors.append(f"{s['skill']}: unknown role {s.get('role')}")
        if not s.get("slash", "").startswith("/"):
            errors.append(f"{s['skill']}: slash command missing")
    for r in rt["routes"]:
        for n in [r["primary"]] + r["required"] + r["optional"] + r["delivery"]:
            if n not in names:
                errors.append(f"Route '{r['type']}' references unregistered skill '{n}'")
    for sp in rt["specials"]:
        for n in sp["use"]:
            if n not in names:
                errors.append(f"Special case references unregistered skill '{n}'")
    md = (REF / "skill-registry.md").read_text(encoding="utf-8")
    for n in names:
        if f"`{n}`" not in md:
            errors.append(f"{n} missing from skill-registry.md")
    if errors:
        print("FAIL")
        for e in errors:
            print(" -", e)
        return 1
    print(f"PASS: {len(names)} skills, {len(rt['routes'])} routes, {len(rt['specials'])} special cases.")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--brief", help="Brief text")
    p.add_argument("--brief-file", help="Path to a brief or script file")
    p.add_argument("--attachments", nargs="*", default=[], help="Attachment file names or URLs")
    p.add_argument("--check-installed", action="store_true", help="Scan skill folders for missing skills")
    p.add_argument("--skills-dir", nargs="*", default=[], help="Extra skill folders to scan")
    p.add_argument("--validate", action="store_true", help="Check registry and routing consistency")
    p.add_argument("--json", action="store_true", help="Print JSON")
    a = p.parse_args()
    if a.validate:
        sys.exit(validate())
    if not (a.brief or a.brief_file or a.attachments):
        p.error("give --brief, --brief-file or --attachments")
    res = build(a)
    if a.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return
    print("Video type candidates:")
    for c in res["video_type_candidates"] or [{"type": "none", "score": 0, "evidence": []}]:
        print(f"  {c['score']:>3}  {c['type']}  ({', '.join(c['evidence'])})")
    if res["chain"]:
        print(f"\nEngine: {res['engine']}\nCandidate chain:")
        for i, c in enumerate(res["chain"], 1):
            print(f"  {i}. {c['slash']:<28} [{c['stage']}]")
        print("Optional: " + ", ".join(res.get("optional", [])))
    if res["specials"]:
        print("\nSpecial cases that may apply:")
        for s in res["specials"]:
            print(f"  - {s['when']}: {', '.join(s['use'])}")
    if res["trigger_matches"]:
        print("\nTrigger-phrase matches: " + ", ".join(f"{t['skill']} ({t['overlap']})" for t in res["trigger_matches"]))
    if res["warnings"]:
        print("\nWarnings:")
        for w in res["warnings"]:
            print("  - " + w)


if __name__ == "__main__":
    main()
