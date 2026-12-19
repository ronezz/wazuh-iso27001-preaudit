---
type: Check
title: 2.2.11 Ensure Samba is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38561.
ids:
  cis: 2.2.11
  wazuh_check: 38561
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1203
  - T1210
  - T1543
  - T1543.002
  mitre_tactics:
  - TA0008
  mitre_mitigations:
  - M1042
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 0f2dd8ce36e681ea58e4a0f883059320114080055929493ac70778f0722ec0f1
---

# Description

The Samba daemon allows system administrators to configure their Linux systems to share file systems and directories with Windows desktops. Samba will advertise the file systems and directories via the Server Message Block (SMB) protocol. Windows desktop users will be able to mount these directories and file systems as letter drives on their systems.[^cis-policy]

# Rationale

If there is no need to mount directories and file systems to Windows systems, then this service should be deleted to reduce the potential attack surface.[^cis-policy]

# Remediation

```text
Run the following command to remove samba: # apt purge samba.
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1210, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38561.
