---
type: Guide
title: Convenciones del wiki
description: Tipos de página, nombres de fichero, campos obligatorios e idioma.
tags:
- okf
- conventions
generated:
  by: human:red
  at: '2026-12-16T12:00:00+01:00'
status: stable
---

# Tipos y nombres de fichero

| type | Carpeta | Nombre de fichero | Identificador en `ids` |
|---|---|---|---|
| Check | `wiki/checks/` | `cis-ubuntu24-<cis>.md` | `cis`, `wazuh_check` |
| Safeguard | `wiki/safeguards/` | `csc-v8-<n.n>.md` | `cis_csc_v8` |
| ISO Control | `wiki/iso27001/` | `a-<n.n>.md` | `iso27001` |
| Technique | `wiki/mitre/techniques/` | `t<id>.md` (subtécnica `t1499-001.md`) | `mitre_technique` |
| Mitigation | `wiki/mitre/mitigations/` | `m<id>.md` | `mitre_mitigation` |
| CVE | `wiki/cves/` | `cve-<año>-<n>.md` | `cve` |
| Synthesis | `wiki/synthesis/` | mismo nombre que la página que explica | el de esa página |
| Source | `sources/<tipo>/` | nombre del fichero oficial con versión | — |

La ruta se deduce del identificador, así que el generador de informes no necesita
buscar: `3.3` → `wiki/safeguards/csc-v8-3.3.md`, `A5.15` → `wiki/iso27001/a-5.15.md`.

# Cabecera YAML

Obligatorios: `type`, `title`, `description`, `ids`, `sources`, `generated`, `status`.
Opcionales: `tags`, `resource` (URL pública oficial), `verified`, `stale_after`,
`superseded_by`. Las síntesis añaden `about` y el `sha256` de cada página citada.
`generated.by` es `script:compile_wiki.py`, `ollama:<modelo>` o `human:<id>`.

# Idioma

- Páginas de hechos: texto literal de la fuente, en inglés.
- Síntesis, README, AGENTS y esta guía: español.
- Fechas en el texto: DD/MM/AAAA. Campos de máquina: ISO 8601 con zona horaria.

# Caducidad

- CVE y KEV: `stale_after` a 30 días de la descarga.
- Síntesis: caduca cuando cambia el `sha256` de una página que cita.
