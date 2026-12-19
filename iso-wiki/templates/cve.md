---
type: CVE
title: "<CVE-AAAA-NNNN>"
description: Vulnerabilidad <CVE> según el NVD y el catálogo KEV de CISA.
tags: [cve, nvd]
resource: https://nvd.nist.gov/vuln/detail/<CVE>
ids:
  cve: <CVE>
  cvss_v3: <puntuación>
  cwe: []
  kev: <true|false>
sources:
- id: nvd
  resource: ../../sources/nvd/<CVE>.md
- id: kev
  resource: ../../sources/kev/<catálogo>.md
generated: {by: "script:compile_wiki.py", at: "<ISO 8601>"}
stale_after: "<descarga + 30 días>"
status: stable
---

# Description
<description literal del NVD>[^nvd]

# Severity
CVSS v3 <puntuación> (<vector>).[^nvd]

# Known exploited
<Sí, con requiredAction literal | No figura en el catálogo KEV>.[^kev]

[^nvd]: API 2.0 del NVD, respuesta para <CVE>.
[^kev]: Catálogo KEV de CISA, versión <fecha>.
