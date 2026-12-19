# Wiki de conocimiento del TFM (pre-auditor ISO/IEC 27001)

Base de conocimiento que usa `generar_informe.py` como única fuente para redactar
el informe de pre-auditoría. Sigue el patrón LLM Wiki de Karpathy con el formato
Open Knowledge Format (OKF) v0.3: Markdown con cabecera YAML, legible por personas
y por programas.

- Reglas para quien mantiene el wiki (script, LLM o persona): [`AGENTS.md`](./AGENTS.md).
- Convenciones y tipos de página: [`wiki/meta/conventions.md`](./wiki/meta/conventions.md).
- Historial de cambios del wiki: [`log.md`](./log.md).
- Punto de entrada: [`index.md`](./index.md).

## Capas

```
tfm-wiki/
├── AGENTS.md        # Esquema: reglas de mantenimiento (lo editan solo personas)
├── README.md        # Este fichero
├── index.md         # GENERADO por scripts/kb.py index
├── log.md           # Historial de ingestas, compilaciones y lint (solo se añade)
├── sources/         # Capa 1: fuentes oficiales intactas + una página por fuente
├── wiki/            # Capa 2: conocimiento, una página por identificador
│   ├── checks/          # Recomendaciones CIS Ubuntu 24.04 (checks SCA de Wazuh)
│   ├── safeguards/      # Safeguards CIS Controls v8
│   ├── iso27001/        # Controles del Anexo A de ISO/IEC 27001:2022
│   ├── mitre/techniques/  # Técnicas MITRE ATT&CK
│   ├── mitre/mitigations/ # Mitigaciones MITRE ATT&CK
│   ├── cves/            # CVE (rama de vulnerabilidades, NVD + KEV)
│   ├── synthesis/       # Síntesis en español escritas por el LLM local (draft)
│   └── meta/            # Convenciones
├── templates/       # Plantilla de cada tipo de página
└── scripts/         # compile_wiki.py y kb.py (pendientes)
```

## Quién escribe qué

| Capa | Quién la escribe | Estado |
|---|---|---|
| `sources/` | Persona (descarga) + script (página de la fuente) | Nunca se modifica |
| `wiki/` salvo `synthesis/` | `scripts/compile_wiki.py`, copiando texto literal | `stable` |
| `wiki/synthesis/` | LLM local (Ollama) | `draft` hasta revisión humana |

## Flujo

1. Descargar una fuente oficial en `sources/<tipo>/` con su versión en el nombre.
2. `python3 scripts/compile_wiki.py` regenera las páginas de hechos.
3. `python3 scripts/compile_wiki.py --sintesis` genera o regenera las síntesis caducadas.
4. `python3 scripts/kb.py check && python3 scripts/kb.py index && python3 scripts/kb.py lint`.
5. Revisar el diff en git, añadir la entrada en `log.md` y hacer commit.

`generar_informe.py` resuelve cada identificador de un hallazgo a su página de forma
determinista (por ejemplo, safeguard `3.3` → `wiki/safeguards/csc-v8-3.3.md`) y solo
pasa al modelo esas páginas.
