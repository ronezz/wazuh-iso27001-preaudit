#!/usr/bin/env python3
import argparse
import csv
import hashlib
import json
import os
import re
from collections import Counter
from datetime import date
from pathlib import Path

import pandas as pd
import yaml

SHEET = "All CIS Controls & Safeguards"

CIS_CONTROLS = {
    "1": "Inventory and Control of Enterprise Assets", "2": "Inventory and Control of Software Assets",
    "3": "Data Protection", "4": "Secure Configuration of Enterprise Assets and Software",
    "5": "Account Management", "6": "Access Control Management", "7": "Continuous Vulnerability Management",
    "8": "Audit Log Management", "9": "Email and Web Browser Protections", "10": "Malware Defenses",
    "11": "Data Recovery", "12": "Network Infrastructure Management", "13": "Network Monitoring and Defense",
    "14": "Security Awareness and Skills Training", "15": "Service Provider Management",
    "16": "Application Software Security", "17": "Incident Response Management", "18": "Penetration Testing",
}
ISO_THEMES = {"5": "Organizational controls", "6": "People controls",
              "7": "Physical controls", "8": "Technological controls"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def iso_id(text):
    m = re.match(r"A?\.?(\d+)\.(\d+)$", str(text).strip())
    return f"A.{int(m[1])}.{int(m[2])}" if m else None


def iso_page(control):
    return f"wiki/iso27001/a-{control[2:]}.md"


def technique_page(t):
    return f"wiki/mitre/techniques/{t.lower().replace('.', '-')}.md"


def mitigation_page(m):
    return f"wiki/mitre/mitigations/{m.lower()}.md"


def link(text, from_dir, to_path):
    return f"[{text}]({os.path.relpath(to_path, from_dir)})"


def natural_key(s):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", str(s))]


class Writer:
    def __init__(self, root, dry_run):
        self.root = Path(root)
        self.dry_run = dry_run
        self.changed = 0
        self.unchanged = 0

    def page(self, path, header, body):
        digest = hashlib.sha256((json.dumps(header, sort_keys=True) + body).encode()).hexdigest()
        target = self.root / path
        if target.exists() and f"content_sha256: {digest}" in target.read_text(encoding="utf-8"):
            self.unchanged += 1
            return
        self.changed += 1
        header = dict(header)
        header["generated"] = {"by": "compile_wiki.py", "at": date.today().isoformat()}
        header["content_sha256"] = digest
        text = "---\n" + yaml.safe_dump(header, sort_keys=False, allow_unicode=True, width=1000)
        text += "---\n\n" + body.strip() + "\n"
        self.file(path, text)

    def file(self, path, text):
        if self.dry_run:
            return
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")


def find_source(root, pattern):
    files = sorted((root / "sources").glob(pattern))
    return files[-1] if files else None


def load_policy(path):
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    for check in data["checks"]:
        compliance = {}
        for item in check.get("compliance") or []:
            for key, value in item.items():
                values = value if isinstance(value, list) else [value]
                compliance.setdefault(key, []).extend(
                    p.strip() for v in values for p in str(v).split(",") if p.strip())
        check["compliance"] = compliance
        refs = check.get("references") or []
        check["references"] = [r.strip() for r in refs.split(",")] if isinstance(refs, str) else refs
    return data.get("policy", {}), data["checks"]


def load_mapping(path):
    sheet = pd.read_excel(path, sheet_name=SHEET, dtype=str).fillna("")
    safeguards = {}
    for _, row in sheet.iterrows():
        sg = row["CIS Safeguard"].strip()
        if not sg:
            continue
        s = safeguards.setdefault(sg, {
            "title": row["Title"].strip(), "description": row["Description"].strip(),
            "asset_type": row.get("Asset Type", "").strip(),
            "function": row.get("Security Function", "").strip(), "ig": "", "iso": []})
        if not s["ig"]:
            s["ig"] = next((ig for ig in ("IG1", "IG2", "IG3") if row.get(ig, "").strip()), "")
        control = iso_id(row["Control #"])
        if control and control not in [c["control"] for c in s["iso"]]:
            s["iso"].append({"control": control, "title": row["Control Title"].strip(),
                             "relationship": row["Relationship"].strip(), "official": True})
    return safeguards


def load_custom_mappings(root):
    path = root / "sources/manual/mapeos_propios.csv"
    custom = {}
    if path.exists():
        with open(path, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                control = iso_id(row["control_iso_27001"])
                if control:
                    custom.setdefault(row["safeguard_v8"].strip(), []).append({
                        "control": control, "title": row.get("titulo_iso", ""), "relationship": "",
                        "official": False, "note": row.get("nota") or "custom mapping"})
    return custom


def load_attack(path):
    objects = json.loads(path.read_text(encoding="utf-8"))["objects"]

    def obsolete(o):
        return o.get("revoked") or o.get("x_mitre_deprecated")

    by_id, stix_ids = {}, {}
    for o in objects:
        if o["type"] not in ("attack-pattern", "course-of-action"):
            continue
        ext = next((r["external_id"] for r in o.get("external_references", [])
                    if r.get("source_name") == "mitre-attack" and r.get("external_id")), None)
        if not ext:
            continue
        stix_ids[o["id"]] = ext
        if ext not in by_id or (obsolete(by_id[ext]) and not obsolete(o)):
            by_id[ext] = o

    mitigates = {}
    for o in objects:
        if o["type"] == "relationship" and o.get("relationship_type") == "mitigates" and not obsolete(o):
            source, target = stix_ids.get(o["source_ref"]), stix_ids.get(o["target_ref"])
            if source and target:
                mitigates.setdefault(target, set()).add(source)

    version = next((o.get("x_mitre_version") for o in objects if o["type"] == "x-mitre-collection"), "?")
    return by_id, mitigates, version


def write_source_pages(writer, paths, policy, attack_version):
    sources = {
        "cis": ("sources/cis/cis-ubuntu24-04-policy.md", f"Wazuh SCA policy {paths['cis'].name}",
                policy.get("name", ""), "Wazuh docker package (files/)"),
        "mapping": ("sources/cis-mapping/cis-controls-v8-iso27001-2022.md",
                    "CIS Controls v8 mapping to ISO/IEC 27001:2022",
                    "Official CIS spreadsheet mapping each safeguard to Annex A controls.",
                    "https://www.cisecurity.org"),
        "mitre": ("sources/mitre/enterprise-attack.md", "MITRE ATT&CK Enterprise (STIX)",
                  f"MITRE ATT&CK STIX bundle, version {attack_version}.",
                  "https://github.com/mitre-attack/attack-stix-data"),
        "kev": ("sources/kev/known-exploited-vulnerabilities.md", "CISA Known Exploited Vulnerabilities",
                "CISA KEV catalog in JSON.", "https://www.cisa.gov/kev"),
    }
    for key, (page, title, description, origin) in sources.items():
        path = paths.get(key)
        if not path:
            continue
        header = {"type": "Source", "title": title, "description": description,
                  "resource": "./" + path.name, "sha256": sha256(path),
                  "size_bytes": path.stat().st_size, "origin": origin, "status": "stable"}
        writer.page(page, header, f"# Source\n\nOriginal file: `{path.name}`. It is never modified.")


def write_check(writer, check, path, policy_file):
    compliance = check["compliance"]
    cis = compliance.get("cis", [str(check["id"])])[0]
    folder = "wiki/checks"
    ids = {"cis": cis, "wazuh_check": check["id"]}
    for key in ("cis_csc_v8", "cis_csc_v7", "mitre_techniques", "mitre_tactics", "mitre_mitigations"):
        if compliance.get(key):
            ids[key] = compliance[key]
    header = {
        "type": "Check", "title": f"{cis} {check['title']}",
        "description": f"CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check {check['id']}.",
        "ids": ids,
        "sources": [{"id": "cis-policy", "resource": os.path.relpath("sources/cis/cis-ubuntu24-04-policy.md", folder)}],
        "status": "stable"}

    parts = []
    for title, field in (("Description", "description"), ("Rationale", "rationale"), ("Impact", "impact")):
        if check.get(field):
            parts.append(f"# {title}\n\n{check[field].strip()}[^cis-policy]")
    if check.get("remediation"):
        parts.append(f"# Remediation\n\n```text\n{check['remediation'].strip()}\n```")
    mappings = []
    if compliance.get("cis_csc_v8"):
        mappings.append("- CIS Controls v8: " + ", ".join(
            link(s, folder, f"wiki/safeguards/csc-v8-{s}.md") for s in compliance["cis_csc_v8"]))
    if compliance.get("mitre_techniques"):
        mappings.append("- MITRE ATT&CK techniques: " + ", ".join(compliance["mitre_techniques"]))
    if compliance.get("mitre_mitigations"):
        mappings.append("- MITRE ATT&CK mitigations: " + ", ".join(compliance["mitre_mitigations"]))
    if mappings:
        parts.append("# Mappings\n\n" + "\n".join(mappings))
    if check["references"]:
        parts.append("# References\n\n" + "\n".join(f"- {r}" for r in check["references"]))
    parts.append(f"[^cis-policy]: Wazuh SCA policy `{policy_file}`, check {check['id']}.")
    writer.page(path, header, "\n\n".join(parts))


def write_safeguard(writer, sg, data, controls, checks):
    folder = "wiki/safeguards"
    control = sg.split(".")[0]
    header = {
        "type": "Safeguard", "title": f"{sg} {data['title']}",
        "description": f"CIS Controls v8 safeguard {sg} and its ISO/IEC 27001:2022 mapping.",
        "ids": {"cis_csc_v8": sg, "cis_control": control, "implementation_group": data["ig"],
                "iso27001": [c["control"] for c in controls]},
        "sources": [{"id": "cis-mapping",
                     "resource": os.path.relpath("sources/cis-mapping/cis-controls-v8-iso27001-2022.md", folder)}],
        "status": "stable"}

    rows = [f"| {link(c['control'], folder, iso_page(c['control']))} | {c['title']} | "
            f"{c['relationship'] or '-'} | {'official' if c['official'] else 'custom: ' + c['note']} |"
            for c in controls]
    table = ("| Control | Title | Relationship | Origin |\n|---|---|---|---|\n" + "\n".join(rows)
             if rows else "The official mapping does not assign any ISO control to this safeguard.")
    parts = [
        f"# Description\n\n{data['description'] or '(no description in the source)'}[^cis-mapping]",
        f"# Classification\n\n- CIS Control {control}: {CIS_CONTROLS.get(control, '')}\n"
        f"- Implementation Group: {data['ig'] or '(not set)'}\n"
        f"- Asset type: {data['asset_type']}\n- Security function: {data['function']}",
        f"# ISO/IEC 27001:2022 mapping\n\n{table}",
        "# Checks mapped to this safeguard\n\n" + "\n".join(f"- {link(t, folder, p)}" for t, p in checks),
        f"[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard {sg}.",
    ]
    writer.page(f"{folder}/csc-v8-{sg}.md", header, "\n\n".join(parts))


def write_iso_control(writer, control, title, safeguards):
    folder = "wiki/iso27001"
    theme = ISO_THEMES.get(control.split(".")[1], "")
    header = {
        "type": "ISO Control", "title": f"{control} {title}",
        "description": f"ISO/IEC 27001:2022 Annex A control {control} and its CIS v8 safeguards.",
        "ids": {"iso27001": control, "theme": theme, "cis_csc_v8": sorted({s for s, *_ in safeguards})},
        "sources": [{"id": "cis-mapping",
                     "resource": os.path.relpath("sources/cis-mapping/cis-controls-v8-iso27001-2022.md", folder)}],
        "status": "stable"}
    rows = "\n".join(
        f"| {link(s, folder, f'wiki/safeguards/csc-v8-{s}.md')} | {t} | {r or '-'} | {'official' if o else 'custom'} |"
        for s, t, r, o in sorted(safeguards))
    body = (f"# Control\n\n{control} {title}.[^cis-mapping]\n\n"
            f"Theme: {theme}. The control text is not included because the standard is not free.\n\n"
            f"# CIS Controls v8 safeguards mapped to this control\n\n"
            f"| Safeguard | Title | Relationship | Origin |\n|---|---|---|---|\n{rows}\n\n"
            f"[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping.")
    writer.page(iso_page(control), header, body)


def write_mitre(writer, mitre_id, obj, version, checks, related, is_technique):
    path = technique_page(mitre_id) if is_technique else mitigation_page(mitre_id)
    folder = os.path.dirname(path)
    url = next((r.get("url") for r in obj.get("external_references", [])
                if r.get("source_name") == "mitre-attack"), None)
    ids = {"mitre_technique" if is_technique else "mitre_mitigation": mitre_id}
    if is_technique:
        ids["tactics"] = [k["phase_name"] for k in obj.get("kill_chain_phases", [])
                          if k.get("kill_chain_name") == "mitre-attack"]
    kind = "technique" if is_technique else "mitigation"
    header = {
        "type": kind.capitalize(), "title": f"{mitre_id} {obj.get('name')}",
        "description": f"MITRE ATT&CK {kind} {mitre_id}, cited by CIS checks in this wiki.",
        "resource": url, "ids": ids,
        "sources": [{"id": "mitre-attack", "resource": os.path.relpath("sources/mitre/enterprise-attack.md", folder)}],
        "status": "stable"}

    parts = [f"# Description\n\n{(obj.get('description') or '(no description in the source)').strip()}[^mitre-attack]"]
    if is_technique:
        parts.append("# Tactics\n\n" + (", ".join(ids["tactics"]) or "(no tactic in the source)"))
        parts.append("# Mitigations in this wiki\n\n" + ("\n".join(
            f"- {link(f'{m} {n}', folder, mitigation_page(m))}" for m, n in related)
            or "None of its mitigations appear in the checks."))
    else:
        parts.append("# Techniques in this wiki it mitigates\n\n" + ("\n".join(
            f"- {link(f'{t} {n}', folder, technique_page(t))}" for t, n in related)
            or "None of the techniques in this wiki."))
    parts.append(f"# Checks that cite this {kind}\n\n" + "\n".join(f"- {link(t, folder, p)}" for t, p in checks))
    parts.append(f"[^mitre-attack]: MITRE ATT&CK Enterprise {version}, {mitre_id}.")
    writer.page(path, header, "\n\n".join(parts))


def write_index(writer, path, title, lines, note=""):
    top = f"# {title}\n\n> Generated by `scripts/compile_wiki.py`. Do not edit by hand.\n\n"
    writer.file(path, top + note + "\n".join(lines) + "\n")


def append_log(root, summary):
    log = root / "log.md"
    text = log.read_text(encoding="utf-8") if log.exists() else "# Log\n"
    today = date.today().isoformat()
    if f"## {today}" not in text:
        text = text.rstrip() + f"\n\n## {today}\n"
    log.write_text(text.rstrip() + f"\n\n- Build: {summary}.\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Build the wiki pages from sources/")
    parser.add_argument("--root", default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    root = Path(args.root)
    writer = Writer(root, args.dry_run)

    paths = {"cis": find_source(root, "cis/*.yml"), "mapping": find_source(root, "cis-mapping/*.xlsx"),
             "mitre": find_source(root, "mitre/*.json"), "kev": find_source(root, "kev/*.json")}
    for key in ("cis", "mapping", "mitre"):
        if not paths[key]:
            raise SystemExit(f"Missing {key} source in sources/")

    policy, checks = load_policy(paths["cis"])
    mapping = load_mapping(paths["mapping"])
    custom = load_custom_mappings(root)
    attack, mitigates, version = load_attack(paths["mitre"])
    print(f"Policy: {len(checks)} checks. Mapping: {len(mapping)} safeguards. ATT&CK version {version}.")

    write_source_pages(writer, paths, policy, version)

    repeated = Counter(c["compliance"].get("cis", [str(c["id"])])[0] for c in checks)
    by_safeguard, by_technique, by_mitigation, check_index = {}, {}, {}, []
    for check in checks:
        cis = check["compliance"].get("cis", [str(check["id"])])[0]
        name = f"{cis}-{check['id']}" if repeated[cis] > 1 else cis
        path = f"wiki/checks/cis-ubuntu24-{name}.md"
        write_check(writer, check, path, paths["cis"].name)
        title = f"{cis} {check['title']}"
        check_index.append((cis, f"- [{title}](./{Path(path).name}) - Wazuh {check['id']}"))
        for sg in check["compliance"].get("cis_csc_v8", []):
            by_safeguard.setdefault(sg, []).append((title, path))
        for t in check["compliance"].get("mitre_techniques", []):
            by_technique.setdefault(t, []).append((title, path))
        for m in check["compliance"].get("mitre_mitigations", []):
            by_mitigation.setdefault(m, []).append((title, path))

    by_control, safeguard_index, not_in_mapping = {}, [], []
    for sg, sg_checks in by_safeguard.items():
        if sg not in mapping:
            not_in_mapping.append(sg)
            continue
        data = mapping[sg]
        controls = data["iso"] + custom.get(sg, [])
        write_safeguard(writer, sg, data, controls, sg_checks)
        for c in controls:
            by_control.setdefault(c["control"], {"title": c["title"], "safeguards": []})["safeguards"].append(
                (sg, data["title"], c["relationship"], c["official"]))
        listed = ", ".join(c["control"] for c in controls) or "no ISO control"
        safeguard_index.append((sg, f"- [{sg} {data['title']}](./csc-v8-{sg}.md) - {data['ig']}, {listed}"))

    iso_index = []
    for control, entry in by_control.items():
        write_iso_control(writer, control, entry["title"], entry["safeguards"])
        iso_index.append((control, f"- [{control} {entry['title']}](./{Path(iso_page(control)).name})"))

    missing, technique_index, mitigation_index = [], [], []
    for t, t_checks in by_technique.items():
        if t not in attack:
            missing.append(t)
            continue
        mits = sorted(m for m in mitigates.get(t, set()) if m in by_mitigation and m in attack)
        write_mitre(writer, t, attack[t], version, t_checks, [(m, attack[m]["name"]) for m in mits], True)
        technique_index.append((t, f"- [{t} {attack[t]['name']}](./techniques/{Path(technique_page(t)).name})"))
    for m, m_checks in by_mitigation.items():
        if m not in attack:
            missing.append(m)
            continue
        techs = sorted(t for t, ms in mitigates.items() if m in ms and t in by_technique and t in attack)
        write_mitre(writer, m, attack[m], version, m_checks, [(t, attack[t]["name"]) for t in techs], False)
        mitigation_index.append((m, f"- [{m} {attack[m]['name']}](./mitigations/{m.lower()}.md)"))

    def sort_lines(lines):
        return [line for _, line in sorted(lines, key=lambda x: natural_key(x[0]))]

    write_index(writer, "wiki/checks/index.md", "CIS Ubuntu 24.04 checks", sort_lines(check_index))
    write_index(writer, "wiki/safeguards/index.md", "CIS Controls v8 safeguards", sort_lines(safeguard_index))
    write_index(writer, "wiki/iso27001/index.md", "ISO/IEC 27001:2022 controls (Annex A)",
                sort_lines(iso_index), "Number and title only: the standard is not free.\n\n")
    write_index(writer, "wiki/mitre/index.md", "MITRE ATT&CK",
                ["## Techniques", ""] + sort_lines(technique_index) + ["", "## Mitigations", ""]
                + sort_lines(mitigation_index))

    summary = (f"{len(check_index)} checks, {len(safeguard_index)} safeguards, {len(iso_index)} ISO controls, "
               f"{len(technique_index)} techniques and {len(mitigation_index)} mitigations "
               f"({writer.changed} pages changed, {writer.unchanged} unchanged)")
    print(summary)
    if not_in_mapping:
        print("Warning: safeguards not in the spreadsheet:", sorted(not_in_mapping, key=natural_key))
    if missing:
        print("Warning: MITRE IDs not found in ATT&CK:", sorted(set(missing)))
    if args.dry_run:
        print("(dry run: nothing written)")
    elif writer.changed:
        append_log(root, summary)


if __name__ == "__main__":
    main()
