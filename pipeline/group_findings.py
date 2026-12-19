#!/usr/bin/env python3
import argparse
import json
from collections import Counter
from datetime import datetime, timezone

import pandas as pd

DEFAULT_SAFEGUARD = "4.1"
RISK_ORDER = {"high": 0, "medium": 1, "low": 2, "": 3}


def parse_ids(text):
    ids = set()
    for part in filter(None, (p.strip() for p in (text or "").split(","))):
        if "-" in part:
            start, end = part.split("-")
            ids.update(range(int(start), int(end) + 1))
        else:
            ids.add(int(part))
    return ids


def load_mapping(path):
    mapping = {}
    for _, row in pd.read_csv(path, dtype=str).fillna("").iterrows():
        controls = [c.strip() for c in row["iso_controls"].split(";") if c.strip()]
        titles = [t.strip() for t in row["iso_titles"].split(";")]
        titles += [""] * (len(controls) - len(titles))
        mapping[row["safeguard"]] = {
            "safeguard_title": row["title"], "ig": row["ig"], "risk": row["risk"],
            "iso_controls": [{"control": c, "title": t} for c, t in zip(controls, titles)],
            "mapping_note": row["note"]}
    return mapping


def evidence(check):
    compliance = check.get("compliance", {})
    return {"check_id": check.get("check_id"), "cis": compliance.get("cis", []),
            "title": check.get("title"), "description": check.get("description"),
            "rationale": check.get("rationale"), "remediation": check.get("remediation"),
            "references": check.get("references"), "mitre_techniques": compliance.get("mitre_techniques", [])}


def main():
    parser = argparse.ArgumentParser(description="Group failed SCA checks into ISO 27001 findings")
    parser.add_argument("--sca", default="data/sca_failed.json")
    parser.add_argument("--mapping", default="data/cis_v8_iso.csv")
    parser.add_argument("-o", "--output", default="data/findings.json")
    parser.add_argument("--min-risk", choices=["high", "medium", "low"], default="low")
    parser.add_argument("--exclude-checks", default="", help="IDs or ranges, e.g. 38500-38521,38532")
    args = parser.parse_args()

    with open(args.sca, encoding="utf-8") as f:
        sca = json.load(f)
    mapping = load_mapping(args.mapping)
    excluded = parse_ids(args.exclude_checks)

    groups, unmapped = {}, set()
    total = skipped = 0
    for agent in sca["agents"]:
        for policy in agent["policies"]:
            for check in policy["failed_checks"]:
                total += 1
                if check.get("check_id") in excluded:
                    skipped += 1
                    continue
                safeguards = check.get("compliance", {}).get("cis_csc_v8", [DEFAULT_SAFEGUARD])
                sg = safeguards[0]
                if sg not in mapping:
                    unmapped.add(sg)
                    continue
                if RISK_ORDER.get(mapping[sg]["risk"], 3) > RISK_ORDER[args.min_risk]:
                    skipped += 1
                    continue

                key = (agent["id"], sg)
                if key not in groups:
                    groups[key] = {"agent": {k: agent.get(k) for k in ("id", "name", "ip", "os")},
                                   "policy": policy.get("policy_id"), "safeguard": sg, **mapping[sg],
                                   "iso_controls": list(mapping[sg]["iso_controls"]),
                                   "extra_safeguards": [], "evidence": []}
                finding = groups[key]
                finding["evidence"].append(evidence(check))
                for other in safeguards[1:]:
                    if other not in mapping:
                        unmapped.add(other)
                        continue
                    if other not in finding["extra_safeguards"]:
                        finding["extra_safeguards"].append(other)
                    for control in mapping[other]["iso_controls"]:
                        if control["control"] not in [c["control"] for c in finding["iso_controls"]]:
                            finding["iso_controls"].append(control)

    findings = sorted(groups.values(), key=lambda f: (RISK_ORDER.get(f["risk"], 3), -len(f["evidence"])))
    for i, finding in enumerate(findings, 1):
        finding["id"] = f"H-{i:03d}"
        finding["check_count"] = len(finding["evidence"])

    coverage = {}
    for finding in findings:
        for c in finding["iso_controls"]:
            entry = coverage.setdefault(c["control"], {"control": c["control"], "title": c["title"],
                                                       "findings": [], "check_count": 0})
            entry["findings"].append(finding["id"])
            entry["check_count"] += finding["check_count"]

    output = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source": {"sca": args.sca, "mapping": args.mapping, "min_risk": args.min_risk,
                   "excluded_checks": args.exclude_checks},
        "summary": {"agents": len({f["agent"]["id"] for f in findings}),
                    "failed_checks": total, "skipped_checks": skipped, "findings": len(findings),
                    "by_risk": dict(Counter(f["risk"] for f in findings)),
                    "iso_controls": len(coverage)},
        "findings": findings,
        "iso_coverage": sorted(coverage.values(), key=lambda c: c["control"]),
    }
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    for finding in findings:
        print(f"{finding['id']} [{finding['risk']:6}] {finding['safeguard']:5} {finding['check_count']:3} checks  "
              + ", ".join(c["control"] for c in finding["iso_controls"]))
    if unmapped:
        print(f"Warning: safeguards missing from {args.mapping}: {sorted(unmapped)}")
    print(f"{len(findings)} findings, {len(coverage)} ISO controls, {skipped} checks skipped. "
          f"Saved to {args.output}")


if __name__ == "__main__":
    main()
