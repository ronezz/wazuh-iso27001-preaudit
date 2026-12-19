---
type: Check
title: 1.8.10 Ensure XDCMP is not enabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38544.
ids:
  cis: 1.8.10
  wazuh_check: 38544
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1040
  - T1056
  - T1056.001
  - T1557
  mitre_tactics:
  - TA0002
  mitre_mitigations:
  - M1050
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 6ffaa705170d37d8b141c5ecd06f22f37999925f2d6f7bbe37c7c484418488f1
---

# Description

X Display Manager Control Protocol (XDMCP) is designed to provide authenticated access to display management services for remote displays.[^cis-policy]

# Rationale

XDMCP is inherently insecure. XDMCP is not a ciphered protocol. This may allow an attacker to capture keystrokes entered by a user XDMCP is vulnerable to man-in-the-middle attacks. This may allow an attacker to steal the credentials of legitimate users by impersonating the XDMCP server.[^cis-policy]

# Remediation

```text
Edit the file /etc/gdm3/custom.conf and remove the line: Enable=true Default Value: false (This is denoted by no Enabled= entry in the file /etc/gdm3/custom.conf in the [xdmcp] section.
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1040, T1056, T1056.001, T1557
- MITRE ATT&CK mitigations: M1050

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38544.
