#!/usr/bin/env python3
import argparse
import csv
import json
from collections import Counter

import pandas as pd

SHEET = "All CIS Controls & Safeguards"
RISK = {"IG1": "high", "IG2": "medium", "IG3": "low"}
DEFAULT_SAFEGUARD = "4.1"


def safeguards_of(check):
    return check["compliance"].get("cis_csc_v8", [DEFAULT_SAFEGUARD])


def load_custom_mappings(path):
    try:
        with open(path, encoding="utf-8") as f:
            return {row["safeguard_v8"].strip(): row for row in csv.DictReader(f)}
    except FileNotFoundError:
        print(f"Warning: {path} not found, no custom mappings")
        return {}


def main():
    parser = argparse.ArgumentParser(description="Map the CIS v8 safeguards of failed checks to ISO 27001")
    parser.add_argument("--sca", default="data/sca_failed.json")
    parser.add_argument("--excel", default="iso-wiki/sources/cis-mapping/CIS_Controls_v8_ISO27001_2022.xlsx")
    parser.add_argument("--custom", default="iso-wiki/sources/manual/mapeos_propios.csv")
    parser.add_argument("-o", "--output", default="data/cis_v8_iso.csv")
    args = parser.parse_args()

    with open(args.sca, encoding="utf-8") as f:
        sca = json.load(f)
    counts = Counter(sg for agent in sca["agents"] for policy in agent["policies"]
                     for check in policy["failed_checks"] for sg in safeguards_of(check))

    sheet = pd.read_excel(args.excel, sheet_name=SHEET, dtype=str).fillna("")
    sheet["CIS Safeguard"] = sheet["CIS Safeguard"].str.strip()
    custom = load_custom_mappings(args.custom)

    rows = []
    for sg, n in counts.most_common():
        matches = sheet[sheet["CIS Safeguard"] == sg]
        row = {"safeguard": sg, "title": "", "ig": "", "risk": "", "iso_controls": "", "iso_titles": "",
               "relationship": "", "failed_checks": n, "note": ""}
        if matches.empty:
            row["note"] = "not in the official mapping"
            rows.append(row)
            continue

        titles = [t for t in matches["Title"].unique() if t]
        if len(titles) > 1:
            print(f"Warning {sg}: several titles {titles}")
        row["title"] = titles[0] if titles else ""
        row["ig"] = next((ig for ig in ("IG1", "IG2", "IG3") if (matches[ig].str.strip() != "").any()), "")
        row["risk"] = RISK.get(row["ig"], "")

        mapped = matches[matches["Control #"].str.strip() != ""]
        if not mapped.empty:
            row["iso_controls"] = "; ".join(mapped["Control #"].str.strip())
            row["iso_titles"] = "; ".join(mapped["Control Title"].str.strip())
            row["relationship"] = "; ".join(mapped["Relationship"].str.strip())
        elif sg in custom:
            row["iso_controls"] = custom[sg]["control_iso_27001"]
            row["iso_titles"] = custom[sg]["titulo_iso"]
            row["note"] = custom[sg]["nota"] or "custom mapping"
        else:
            row["note"] = "no ISO control in the official mapping"
        rows.append(row)

    table = pd.DataFrame(rows)
    table.to_csv(args.output, index=False)
    print(table[["safeguard", "title", "ig", "iso_controls", "failed_checks"]].to_string(index=False))
    print(f"Saved to {args.output}")


if __name__ == "__main__":
    main()
