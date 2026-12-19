---
type: Check
title: 1.6.1.4 Ensure all AppArmor Profiles are enforcing.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38536.
ids:
  cis: 1.6.1.4
  wazuh_check: 38536
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1068
  - T1565
  - T1565.001
  - T1565.003
  mitre_tactics:
  - TA0005
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 8c67c43fec90981a34c3616557071eade7907dbff05ec7cf921c3679a5058939
---

# Description

AppArmor profiles define what resources applications are able to access.[^cis-policy]

# Rationale

Security configuration requirements vary from site to site. Some sites may mandate a policy that is stricter than the default policy, which is perfectly acceptable. This item is intended to ensure that any policies that exist on the system are activated.[^cis-policy]

# Remediation

```text
Run the following command to set all profiles to enforce mode: # aa-enforce /etc/apparmor.d/* Note: Any unconfined processes may need to have a profile created or activated for them and then be restarted.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1068, T1565, T1565.001, T1565.003

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38536.
