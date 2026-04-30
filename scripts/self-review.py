#!/usr/bin/env python3
"""
self-review.py — Monthly self-evaluation for the nng-agent skill.

Goal: detect whether the skill's outputs are getting better or worse over time
so the user can tweak it deliberately or roll back changes that made things
worse. Designed to be invoked monthly (cron / scheduled task / by hand).

What it does, in order:

1. Snapshot current skill state — record file sizes, line counts, and last-modified
   times for every file in references/ and scripts/, plus the SKILL.md.
2. Read the prior snapshot (if any) and compute deltas — what's changed since last review.
3. Tally the design-references/ library — total entries, additions, citations
   (parsed from any review markdown the user has saved in the same project).
4. Check the NNg articles index for staleness — how many entries since last refresh.
5. Emit a self-review report at self-review/YYYY-MM-DD-self-review.md describing:
     - what changed
     - what looks healthy
     - what looks worrying (regressions)
     - one or two concrete tweaks to consider for next month

The report is *advisory*. It does not edit any other file. The user reads it
and decides what to do.

Usage:
    python3 self-review.py             # run review, write report
    python3 self-review.py --print     # print report to stdout instead of writing
"""

from __future__ import annotations

import argparse
import datetime
import json
from pathlib import Path
from typing import Iterable

SKILL_DIR = Path(__file__).resolve().parent.parent
REFERENCES = SKILL_DIR / "references"
SCRIPTS = SKILL_DIR / "scripts"
DESIGN_REFS = SKILL_DIR / "design-references"
SELF_REVIEW_DIR = SKILL_DIR / "self-review"
STATE_PATH = SELF_REVIEW_DIR / ".state.json"


def snapshot_files(*paths: Path) -> dict:
    out: dict[str, dict] = {}
    for base in paths:
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.is_file() and not path.name.startswith("."):
                rel = str(path.relative_to(SKILL_DIR))
                stat = path.stat()
                with path.open("rb") as fh:
                    line_count = sum(1 for _ in fh)
                out[rel] = {
                    "size": stat.st_size,
                    "mtime": stat.st_mtime,
                    "lines": line_count,
                }
    return out


def count_articles_index(text: str) -> int:
    return text.count("https://www.nngroup.com/articles/")


def count_design_references(base: Path) -> dict[str, int]:
    counts: dict[str, int] = {}
    if not base.exists():
        return counts
    for sub in base.iterdir():
        if sub.is_dir() and not sub.name.startswith("."):
            counts[sub.name] = sum(1 for f in sub.glob("*.md") if f.name != "README.md")
    return counts


def diff_snapshots(prev: dict, curr: dict) -> dict:
    added = sorted(set(curr) - set(prev))
    removed = sorted(set(prev) - set(curr))
    changed = []
    for path in set(prev) & set(curr):
        if prev[path]["size"] != curr[path]["size"] or prev[path]["lines"] != curr[path]["lines"]:
            changed.append({
                "path": path,
                "delta_lines": curr[path]["lines"] - prev[path]["lines"],
                "delta_bytes": curr[path]["size"] - prev[path]["size"],
            })
    return {"added": added, "removed": removed, "changed": sorted(changed, key=lambda c: -abs(c["delta_lines"]))}


def render_report(today: str, prev_state: dict | None, curr_state: dict, design_refs: dict[str, int]) -> str:
    lines: list[str] = []
    lines.append(f"# nng-agent self-review — {today}")
    lines.append("")
    lines.append("Advisory report. Read this and decide what to tweak. The script does not edit anything else.")
    lines.append("")
    lines.append("## Skill surface area")
    total_lines = sum(f["lines"] for f in curr_state["files"].values())
    total_files = len(curr_state["files"])
    lines.append(f"- Files: {total_files}")
    lines.append(f"- Total lines: {total_lines:,}")
    lines.append(f"- NNg articles indexed: {curr_state['nng_article_count']}")
    lines.append("")

    if prev_state:
        prev_review = prev_state.get("date", "(unknown)")
        lines.append(f"## Changes since last review ({prev_review})")
        lines.append("")
        diff = diff_snapshots(prev_state["files"], curr_state["files"])
        if not (diff["added"] or diff["removed"] or diff["changed"]):
            lines.append("- No file-level changes. The skill is stable.")
        else:
            if diff["added"]:
                lines.append("**New files:**")
                for p in diff["added"]:
                    lines.append(f"- `{p}`")
                lines.append("")
            if diff["removed"]:
                lines.append("**Removed files:**")
                for p in diff["removed"]:
                    lines.append(f"- `{p}`")
                lines.append("")
            if diff["changed"]:
                lines.append("**Modified files (top 10 by line delta):**")
                for c in diff["changed"][:10]:
                    sign = "+" if c["delta_lines"] >= 0 else ""
                    lines.append(f"- `{c['path']}` ({sign}{c['delta_lines']} lines, {sign}{c['delta_bytes']} bytes)")
                lines.append("")

        prev_articles = prev_state.get("nng_article_count", 0)
        delta_articles = curr_state["nng_article_count"] - prev_articles
        if delta_articles != 0:
            lines.append(f"NNg article count changed: {prev_articles} → {curr_state['nng_article_count']} ({delta_articles:+d}).")
            lines.append("")
    else:
        lines.append("## First self-review")
        lines.append("No prior snapshot found. This run establishes the baseline.")
        lines.append("")

    lines.append("## Design references library")
    if not design_refs:
        lines.append("- Library is empty — no saved Mobbin/Awwwards/competitor references yet.")
        lines.append("- *Action:* the next time you find a high-quality reference, save it under `design-references/<category>/` per the README.")
    else:
        total_refs = sum(design_refs.values())
        lines.append(f"- Total saved references: {total_refs}")
        for cat, n in sorted(design_refs.items(), key=lambda x: -x[1]):
            lines.append(f"  - {cat}/: {n}")
        if prev_state:
            prev_refs = prev_state.get("design_refs", {})
            prev_total = sum(prev_refs.values())
            delta = total_refs - prev_total
            if delta > 0:
                lines.append(f"- Net additions since last review: +{delta}.")
            elif delta < 0:
                lines.append(f"- *Concern:* {-delta} references removed since last review — verify intentional.")
            else:
                lines.append("- No net change since last review.")
    lines.append("")

    lines.append("## Health checks")
    health: list[str] = []

    if curr_state["nng_article_count"] < 100:
        health.append("- *Concern:* fewer than 100 articles in the NNg index. Run `scripts/update-articles.py --apply` to refresh.")
    if not design_refs:
        health.append("- *Concern:* design-references/ is empty. The library compounds value over months — start saving.")
    if total_lines > 12_000:
        health.append("- *Note:* skill is approaching 12k lines total. Watch for redundancy across reference files.")
    if total_lines < 2_000:
        health.append("- *Note:* skill body is small. If reviews are routinely missing principles, the references may need to grow.")

    if not health:
        health.append("- All routine checks pass.")
    lines.extend(health)
    lines.append("")

    lines.append("## Suggested tweaks for next month")
    lines.append("")
    lines.append("These are heuristics — the user decides whether to act on them:")
    lines.append("")
    lines.append("1. If reviews are landing flat or formulaic, re-read `references/anti-defaultism.md` and check whether the SKILL.md is invoking it on every review.")
    lines.append("2. If users keep redirecting on confidence-tagged options, recalibrate — see `references/confidence-framework.md` §calibration audits.")
    lines.append("3. If a single reference file is over 600 lines, split it. Progressive disclosure favors smaller, topic-scoped files.")
    lines.append("4. If the design-references library has tags with only one entry, the tag is too narrow — consolidate.")
    lines.append("5. Run `scripts/update-articles.py --check-stale` to verify the NNg index isn't accumulating dead links.")
    lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("Generated by `scripts/self-review.py`. Snapshot stored at `self-review/.state.json`.")
    return "\n".join(lines) + "\n"


def main(argv: Iterable[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--print", dest="print_only", action="store_true", help="Print report to stdout instead of writing it.")
    args = p.parse_args(list(argv) if argv is not None else None)

    SELF_REVIEW_DIR.mkdir(exist_ok=True)

    today = datetime.date.today().isoformat()

    files = snapshot_files(REFERENCES, SCRIPTS, SKILL_DIR / "SKILL.md")
    nng_index = REFERENCES / "nng-articles-index.md"
    nng_count = count_articles_index(nng_index.read_text(encoding="utf-8")) if nng_index.exists() else 0
    design_refs = count_design_references(DESIGN_REFS)

    curr_state = {
        "date": today,
        "files": files,
        "nng_article_count": nng_count,
        "design_refs": design_refs,
    }

    prev_state: dict | None = None
    if STATE_PATH.exists():
        try:
            prev_state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            prev_state = None

    report = render_report(today, prev_state, curr_state, design_refs)

    if args.print_only:
        print(report)
    else:
        report_path = SELF_REVIEW_DIR / f"{today}-self-review.md"
        report_path.write_text(report, encoding="utf-8")
        STATE_PATH.write_text(json.dumps(curr_state, indent=2), encoding="utf-8")
        print(f"Wrote report to {report_path}")
        print(f"Updated state at {STATE_PATH}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
