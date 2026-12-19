---
type: Check
title: 1.5.2 Ensure prelink is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38530.
ids:
  cis: 1.5.2
  wazuh_check: 38530
  cis_csc_v8:
  - '3.14'
  cis_csc_v7:
  - '14.9'
  mitre_techniques:
  - T1055
  - T1055.009
  - T1065
  - T1065.001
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
content_sha256: f1b0d38e628de2d564da615f36574e25a233a5230f778be87f076f1dc951c9a7
---

# Description

prelink is a program that modifies ELF shared libraries and ELF dynamically linked binaries in such a way that the time needed for the dynamic linker to perform relocations at startup significantly decreases.[^cis-policy]

# Rationale

The prelinking feature can interfere with the operation of AIDE, because it changes binaries. Prelinking can also increase the vulnerability of the system if a malicious user is able to compromise a common library such as libc.[^cis-policy]

# Remediation

```text
Run the following command to restore binaries to normal: # prelink -ua Uninstall prelink using the appropriate package manager or manual installation: # apt purge prelink.
```

# Mappings

- CIS Controls v8: [3.14](../safeguards/csc-v8-3.14.md)
- MITRE ATT&CK techniques: T1055, T1055.009, T1065, T1065.001
- MITRE ATT&CK mitigations: M1050

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38530.
