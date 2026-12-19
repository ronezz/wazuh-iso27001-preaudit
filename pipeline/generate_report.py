#!/usr/bin/env python3
import argparse
import json
import re
import time
from collections import Counter
from datetime import date
from pathlib import Path

import yaml
from docx import Document
from ollama import chat
from pydantic import BaseModel


class Sentence(BaseModel):
    text: str
    source: str
    quote: str


class Answer(BaseModel):
    description: list[Sentence]
    impact: list[Sentence]
    recommendation: list[Sentence]


MINIMUM = {"description": 2, "impact": 1, "recommendation": 1}
HEADINGS = {"description": "Descripción", "impact": "Impacto", "recommendation": "Recomendación"}
RISK_ES = {"high": "alto", "medium": "medio", "low": "bajo"}

SYSTEM = ("Eres un auditor que redacta informes de pre-auditoría técnica ISO/IEC 27001:2022 en español. "
          "Solo puedes usar la información de los documentos que se te entregan. Si algo no aparece en "
          "ellos, no lo escribas. Cada frase debe estar respaldada por un fragmento copiado "
          "literalmente de uno de esos documentos.")

INSTRUCTIONS = """Redacta el hallazgo de <hallazgo> usando SOLO los documentos de <documentos>.
Devuelve un JSON con tres listas de frases:
- description: 2 a 5 frases sobre qué se incumple y en qué activo.
- impact: 1 a 4 frases sobre las consecuencias de no corregirlo.
- recommendation: 1 a 4 frases sobre qué hacer, en lenguaje de gestión, sin comandos.

Cada frase tiene:
- text: una frase en español de 8 a 40 palabras.
- source: el id exacto del documento que la respalda (por ejemplo "check:5.1.2").
- quote: de 3 a 30 palabras copiadas EXACTAMENTE de ese documento, en inglés.

No menciones controles, safeguards ni técnicas que no aparezcan en los documentos.
No escribas comandos, rutas de ficheros ni código. No uses Markdown."""

SKIPPED_SECTIONS = {"Remediation", "References", "Mappings", "Checks mapped to this safeguard",
                    "Checks that cite this technique", "Checks that cite this mitigation",
                    "Mitigations in this wiki", "Techniques in this wiki it mitigates"}

ID_PATTERN = re.compile(r"\b(?:A\.?\d{1,2}\.\d{1,2}|T\d{4}(?:\.\d{3})?|TA\d{4}|M\d{4}|CVE-\d{4}-\d{4,}|"
                        r"\d{1,2}\.\d{1,2}(?:\.\d{1,2}){0,2})\b")
COMMAND_PATTERN = re.compile(r"`|\b(chmod|chown|apt|apt-get|systemctl|sudo|echo|printf|grep|sed)\b|/etc/\S+\.\w+")
ENGLISH = {"the", "and", "of", "to", "is", "are", "with", "this", "that", "be", "should", "must"}
SPANISH = {"el", "la", "de", "que", "los", "las", "y", "en", "es", "por", "se", "un", "una", "del"}


def iso(control):
    m = re.match(r"A?\.?(\d+)\.(\d+)$", str(control).strip())
    return f"A.{int(m[1])}.{int(m[2])}" if m else str(control)


def normalize(text):
    text = text.replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", text).strip().lower()


def read_page(path):
    _, header, body = path.read_text(encoding="utf-8").split("---", 2)
    return yaml.safe_load(header) or {}, body


def excerpt(body, limit):
    lines, section = [], None
    for line in body.splitlines():
        if line.startswith("# "):
            section = line[2:].strip()
            if section not in SKIPPED_SECTIONS:
                lines.append(section + ":")
        elif section not in SKIPPED_SECTIONS and not line.startswith("[^"):
            lines.append(line)
    text = "\n".join(lines)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[\^[^\]]+\]", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text[:limit]


def check_page(wiki, evidence):
    cis = evidence["cis"][0]
    with_id = wiki / f"wiki/checks/cis-ubuntu24-{cis}-{evidence['check_id']}.md"
    if with_id.exists():
        return f"{cis}-{evidence['check_id']}", with_id
    return cis, wiki / f"wiki/checks/cis-ubuntu24-{cis}.md"


def load_documents(wiki, finding, max_checks=8, page_limit=1200, total_limit=14000):
    docs, missing = {}, []

    def add(doc_id, path, limit):
        if doc_id in docs:
            return
        if not path.exists():
            missing.append(doc_id)
            return
        header, body = read_page(path)
        text = f"Title: {header.get('title', doc_id)}\n" + excerpt(body, limit)
        docs[doc_id] = {"text": text[:limit], "path": str(path.relative_to(wiki)), "ids": header.get("ids", {})}

    sg = finding["safeguard"]
    add(f"safeguard:{sg}", wiki / f"wiki/safeguards/csc-v8-{sg}.md", page_limit)
    for c in finding["iso_controls"]:
        control = iso(c["control"])
        add(f"iso:{control}", wiki / f"wiki/iso27001/a-{control[2:]}.md", page_limit)
    for evidence in [e for e in finding["evidence"] if e.get("cis")][:max_checks]:
        name, path = check_page(wiki, evidence)
        add(f"check:{name}", path, page_limit)

    techniques = Counter(t for e in finding["evidence"] for t in e.get("mitre_techniques", []))
    for t, _ in techniques.most_common(2):
        add(f"mitre:{t}", wiki / "wiki/mitre/techniques" / f"{t.lower().replace('.', '-')}.md", page_limit // 2)
    mitigations = Counter(m for k, d in docs.items() if k.startswith("check:")
                          for m in d["ids"].get("mitre_mitigations", []))
    for m, _ in mitigations.most_common(2):
        add(f"mitre:{m}", wiki / "wiki/mitre/mitigations" / f"{m.lower()}.md", page_limit // 2)

    total, kept = 0, {}
    for doc_id, doc in docs.items():
        if total + len(doc["text"]) > total_limit:
            missing.append(f"{doc_id} (too long)")
            continue
        total += len(doc["text"])
        kept[doc_id] = doc
    return kept, missing


def allowed_ids(finding, docs):
    allowed = {finding["safeguard"]} | {iso(c["control"]) for c in finding["iso_controls"]}
    for e in finding["evidence"]:
        allowed |= set(e.get("cis", []))
    for doc in docs.values():
        for value in doc["ids"].values():
            for x in value if isinstance(value, list) else [value]:
                if isinstance(x, (str, int)):
                    allowed.add(str(x))
    return {iso(x) if re.match(r"A\.?\d", x) else x for x in allowed}


def problems(sentence, docs, allowed):
    found = []
    if sentence.source not in docs:
        found.append(f"unknown source: {sentence.source}")
    else:
        quote = normalize(sentence.quote)
        if len(quote.split()) < 3:
            found.append("quote too short")
        elif quote not in normalize(docs[sentence.source]["text"]):
            found.append(f"quote not found in {sentence.source}")

    if not 6 <= len(sentence.text.split()) <= 60:
        found.append("wrong length")

    text = re.sub(r"\b\d{1,3}(\.\d{1,3}){3}\b", "", sentence.text)
    text = re.sub(r"(?i)ubuntu\s+\d{2}\.\d{2}", "", text)
    cited = {iso(x) if re.match(r"A\.?\d", x) else x for x in ID_PATTERN.findall(text)}
    unknown = sorted(cited - allowed)
    if unknown:
        found.append("id not in the documents: " + ", ".join(unknown))

    if COMMAND_PATTERN.search(sentence.text):
        found.append("contains commands or paths")
    words = re.findall(r"[a-záéíóúñ]+", sentence.text.lower())
    english = sum(w in ENGLISH for w in words)
    if english >= 2 and english > sum(w in SPANISH for w in words):
        found.append("not in Spanish")
    return found


def review(answer, docs, allowed):
    result = {}
    for section in MINIMUM:
        seen, checked = set(), []
        for sentence in getattr(answer, section)[:5]:
            issues = problems(sentence, docs, allowed)
            if normalize(sentence.text) in seen:
                issues.append("repeated sentence")
            seen.add(normalize(sentence.text))
            checked.append((sentence, issues))
        result[section] = checked
    return result


def valid(reviewed, section):
    return [s for s, issues in reviewed.get(section, []) if not issues]


def complete(reviewed):
    return all(len(valid(reviewed, s)) >= n for s, n in MINIMUM.items())


def ask(model, prompt, num_ctx):
    r = chat(model=model,
             messages=[{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}],
             format=Answer.model_json_schema(),
             options={"temperature": 0, "num_ctx": num_ctx})
    return Answer.model_validate_json(r.message.content)


def build_prompt(finding, docs):
    blocks = "\n".join(f'<documento id="{k}">\n{d["text"]}\n</documento>' for k, d in docs.items())
    data = {"safeguard_cis_v8": finding["safeguard"], "titulo": finding["safeguard_title"],
            "riesgo": RISK_ES.get(finding["risk"], finding["risk"]),
            "controles_iso": [iso(c["control"]) for c in finding["iso_controls"]],
            "activo": f'{finding["agent"].get("name")} ({finding["agent"].get("ip")})',
            "checks_fallidos": finding["check_count"]}
    return (f"<documentos>\n{blocks}\n</documentos>\n"
            f"<hallazgo>\n{json.dumps(data, ensure_ascii=False)}\n</hallazgo>\n"
            f"<instrucciones>\n{INSTRUCTIONS}\n</instrucciones>")


def write_finding(finding, docs, model, retries, num_ctx):
    allowed = allowed_ids(finding, docs)
    base = build_prompt(finding, docs)
    prompt = base
    best, best_count, attempts = None, -1, []

    for n in range(1, retries + 2):
        start = time.time()
        try:
            reviewed = review(ask(model, prompt, num_ctx), docs, allowed)
        except Exception as e:
            seconds = round(time.time() - start, 1)
            print(f"  attempt {n}: call failed ({seconds} s): {e}")
            attempts.append({"attempt": n, "seconds": seconds, "error": str(e)[:300]})
            continue

        seconds = round(time.time() - start, 1)
        proposed = sum(len(items) for items in reviewed.values())
        ok = sum(len(valid(reviewed, s)) for s in MINIMUM)
        rejected = [{"section": section, "text": s.text, "source": s.source, "quote": s.quote, "reasons": issues}
                    for section, items in reviewed.items() for s, issues in items if issues]
        attempts.append({"attempt": n, "seconds": seconds, "proposed": proposed, "valid": ok, "rejected": rejected})
        print(f"  attempt {n}: {ok}/{proposed} valid sentences ({seconds} s)")

        if ok > best_count:
            best, best_count = reviewed, ok
        if complete(reviewed):
            break

        fixes = [f'- [{r["section"]}] "{r["text"][:120]}": {"; ".join(r["reasons"])}.' for r in rejected]
        fixes += [f"- La sección {s} necesita al menos {m} frases válidas."
                  for s, m in MINIMUM.items() if len(valid(reviewed, s)) < m]
        prompt = (base + "\n<correcciones>\nEstas frases de tu respuesta anterior se han rechazado:\n"
                  + "\n".join(fixes)
                  + "\nVuelve a redactar. Copia las citas literalmente de los documentos.\n</correcciones>")
    return best, attempts


def add_table(doc, header, rows):
    table = doc.add_table(rows=1, cols=len(header))
    table.style = "Table Grid"
    for i, text in enumerate(header):
        table.rows[0].cells[i].text = text
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)


def controls_text(finding, with_titles=False):
    if with_titles:
        return "; ".join(f'{iso(c["control"])} {c["title"]}' for c in finding["iso_controls"])
    return ", ".join(iso(c["control"]) for c in finding["iso_controls"])


def build_docx(data, results, output, model):
    findings, summary = data["findings"], data["summary"]
    doc = Document()
    doc.add_heading("Informe de pre-auditoría técnica ISO/IEC 27001:2022", 0)
    doc.add_paragraph(f"Fecha: {date.today().isoformat()}. Redactado con {model} en local.")

    doc.add_heading("Alcance y método", 1)
    doc.add_paragraph(
        "Evaluación automática de la configuración (SCA de Wazuh) frente al CIS Benchmark de Ubuntu 24.04, "
        "con correspondencia a ISO/IEC 27001:2022 mediante el mapeo oficial de CIS Controls v8. Es una "
        "pre-auditoría técnica: no evalúa controles organizativos, de personas ni físicos. Cada frase "
        "redactada lleva una referencia [n] a la página del wiki que la respalda, cuya cita se ha "
        "comprobado de forma automática.")

    doc.add_heading("Resumen ejecutivo", 1)
    risks = summary.get("by_risk", {})
    doc.add_paragraph(
        f"Se han identificado {summary['findings']} hallazgos a partir de "
        f"{summary['failed_checks'] - summary['skipped_checks']} comprobaciones fallidas, que afectan "
        f"a {summary['iso_controls']} controles del Anexo A. Por nivel de riesgo: "
        f"{risks.get('high', 0)} alto, {risks.get('medium', 0)} medio y {risks.get('low', 0)} bajo.")
    add_table(doc, ["ID", "Safeguard CIS v8", "Riesgo", "Controles ISO", "Checks"],
              [[f["id"], f'{f["safeguard"]} {f["safeguard_title"]}', RISK_ES.get(f["risk"], f["risk"]),
                controls_text(f), f["check_count"]] for f in findings])

    doc.add_heading("Hallazgos", 1)
    for finding in findings:
        doc.add_heading(f'{finding["id"]} - CIS {finding["safeguard"]} {finding["safeguard_title"]}', 2)
        add_table(doc, ["Riesgo", "IG", "Controles ISO", "Activo"],
                  [[RISK_ES.get(finding["risk"], finding["risk"]), finding["ig"], controls_text(finding, True),
                    f'{finding["agent"].get("name")} ({finding["agent"].get("ip")})']])
        if finding.get("mapping_note"):
            doc.add_paragraph(f'Nota de mapeo: {finding["mapping_note"]}.')

        result = results.get(finding["id"])
        references = []
        for section, heading in HEADINGS.items():
            doc.add_heading(heading, 3)
            if result is None:
                doc.add_paragraph("[NO REDACTADO: hallazgo fuera de esta ejecución (opción --limit)]")
                continue
            sentences = valid(result["reviewed"] or {}, section)
            if len(sentences) < MINIMUM[section]:
                doc.add_paragraph("[PENDIENTE DE REVISIÓN: no hay suficientes frases respaldadas por el wiki]")
            paragraph = []
            for s in sentences:
                references.append(s)
                paragraph.append(f"{s.text.rstrip('.')} [{len(references)}].")
            if paragraph:
                doc.add_paragraph(" ".join(paragraph))

        if references:
            doc.add_heading("Referencias", 3)
            for i, s in enumerate(references, 1):
                path = result["docs"].get(s.source, {}).get("path", "")
                doc.add_paragraph(f"[{i}] {s.source} ({path}): «{s.quote}»")
        doc.add_heading("Evidencias (checks CIS fallidos)", 3)
        for e in finding["evidence"]:
            doc.add_paragraph(f'[{", ".join(e.get("cis", []))}] {e["title"]}', style="List Bullet")

    doc.add_heading("Cobertura ISO/IEC 27001:2022", 1)
    add_table(doc, ["Control", "Título", "Hallazgos", "Checks"],
              [[iso(c["control"]), c["title"], ", ".join(c["findings"]), c["check_count"]]
               for c in data["iso_coverage"]])

    doc.add_heading("Anexo: remediación del CIS Benchmark", 1)
    for finding in findings:
        doc.add_heading(f'{finding["id"]} - CIS {finding["safeguard"]}', 2)
        for e in finding["evidence"]:
            doc.add_paragraph(f'[{", ".join(e.get("cis", []))}] {e["title"]}', style="List Bullet")
            doc.add_paragraph(e.get("remediation") or "Sin remediación en la política.")
    doc.save(output)


def main():
    parser = argparse.ArgumentParser(description="ISO 27001 pre-audit report backed by the wiki")
    parser.add_argument("-i", "--input", default="data/findings.json")
    parser.add_argument("-o", "--output", default="reports/report.docx")
    parser.add_argument("--wiki", default="iso-wiki")
    parser.add_argument("--model", default="qwen3:8b")
    parser.add_argument("--retries", type=int, default=2)
    parser.add_argument("--num-ctx", type=int, default=8192)
    parser.add_argument("--max-checks", type=int, default=8)
    parser.add_argument("--limit", type=int, default=0, help="only write the first N findings")
    args = parser.parse_args()

    wiki = Path(args.wiki).expanduser()
    if not (wiki / "wiki").is_dir():
        raise SystemExit(f"Wiki not found in {wiki}")
    with open(args.input, encoding="utf-8") as f:
        data = json.load(f)
    findings = data["findings"][:args.limit] if args.limit else data["findings"]

    results, details, start = {}, [], time.time()
    for finding in findings:
        docs, missing = load_documents(wiki, finding, max_checks=args.max_checks)
        print(f'{finding["id"]} (CIS {finding["safeguard"]}): {len(docs)} wiki pages'
              + (f", missing: {', '.join(missing)}" if missing else ""))

        has_checks = any(k.startswith("check:") for k in docs)
        has_safeguard = any(k.startswith("safeguard:") for k in docs)
        if has_checks and has_safeguard:
            reviewed, attempts = write_finding(finding, docs, args.model, args.retries, args.num_ctx)
        else:
            print("  SKIPPED: the wiki has no safeguard or check pages for this finding")
            reviewed, attempts = None, [{"attempt": 0, "error": "missing wiki pages"}]

        results[finding["id"]] = {"reviewed": reviewed, "docs": docs}
        details.append({
            "id": finding["id"], "documents": list(docs), "missing": missing,
            "complete": bool(reviewed) and complete(reviewed), "attempts": attempts,
            "valid_sentences": {s: [x.model_dump() for x in valid(reviewed or {}, s)] for s in MINIMUM}})

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    build_docx(data, results, args.output, args.model)

    attempts = [a for d in details for a in d["attempts"]]
    proposed = sum(a.get("proposed", 0) for a in attempts)
    ok = sum(a.get("valid", 0) for a in attempts)
    reasons = Counter(r.split(":")[0] for a in attempts for x in a.get("rejected", []) for r in x["reasons"])
    log = {"model": args.model, "findings": len(details), "complete": sum(d["complete"] for d in details),
           "proposed": proposed, "valid": ok, "validity_rate": round(ok / proposed, 3) if proposed else None,
           "rejections_by_reason": dict(reasons), "seconds": round(time.time() - start, 1), "details": details}
    log_path = args.output.rsplit(".", 1)[0] + "_log.json"
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)

    print(f"\n{log['complete']}/{len(details)} complete findings, {ok}/{proposed} valid sentences, {log['seconds']} s")
    print(f"Report: {args.output}. Log: {log_path}")


if __name__ == "__main__":
    main()
