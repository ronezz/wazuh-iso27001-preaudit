---
type: Check
title: 1.1.9 Disable Automounting.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38525.
ids:
  cis: 1.1.9
  wazuh_check: 38525
  cis_csc_v8:
  - '10.3'
  cis_csc_v7:
  - '8.5'
  mitre_techniques:
  - T1068
  - T1203
  - T1211
  - T1212
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 9db76e1904f4ad5a59dc77cc2f17a55db064577f42b73b679e4d611951dfd81b
---

# Description

autofs allows automatic mounting of devices, typically including CD/DVDs and USB drives.[^cis-policy]

# Rationale

With automounting enabled anyone with physical access could attach a USB drive or disc and have its contents available in system even if they lacked permissions to mount it themselves.[^cis-policy]

# Impact

The use of portable hard drives is very common for workstation users. If your organization allows the use of portable storage or media on workstations and physical access controls to workstations is considered adequate there is little value add in turning off automounting.[^cis-policy]

# Remediation

```text
If there are no other packages that depends on autofs, remove the package with: # apt purge autofs OR if there are dependencies on the autofs package: Run the following commands to mask autofs: # systemctl stop autofs # systemctl mask autofs Additional Information: This control should align with the tolerance of the use of portable drives and optical media in the organization. On a server requiring an admin to manually mount media can be part of defense-in-depth to reduce the risk of unapproved software or information being introduced or proprietary software or information being exfiltrated. If admins commonly use flash drives and Server access has sufficient physical controls, requiring manual mounting may not increase security.
```

# Mappings

- CIS Controls v8: [10.3](../safeguards/csc-v8-10.3.md)
- MITRE ATT&CK techniques: T1068, T1203, T1211, T1212

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38525.
