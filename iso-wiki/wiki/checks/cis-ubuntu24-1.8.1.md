---
type: Check
title: 1.8.1 Ensure GNOME Display Manager is removed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38543.
ids:
  cis: 1.8.1
  wazuh_check: 38543
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1543
  - T1543.002
  mitre_tactics:
  - TA0002
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 3fd7f1a06620520aeedef16977c8aa0a85d3ea4e7487a270a780a2cd2452cb7b
---

# Description

The GNOME Display Manager (GDM) is a program that manages graphical display servers and handles graphical user logins.[^cis-policy]

# Rationale

If a Graphical User Interface (GUI) is not required, it should be removed to reduce the attack surface of the system.[^cis-policy]

# Impact

Removing the GNOME Display manager will remove the Graphical User Interface (GUI) from the system.[^cis-policy]

# Remediation

```text
Run the following command to uninstall gdm3: # apt purge gdm3.
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1543, T1543.002

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38543.
