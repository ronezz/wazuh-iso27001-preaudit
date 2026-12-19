---
type: Check
title: 1.6.1.3 Ensure all AppArmor Profiles are in enforce or complain mode.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38535.
ids:
  cis: 1.6.1.3
  wazuh_check: 38535
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_tactics:
  - TA0005
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: a96d1dc6274d51561cebaede5e8fda2d8ff56abee157dd2a5b5af57dce0ba1d4
---

# Description

AppArmor profiles define what resources applications are able to access.[^cis-policy]

# Rationale

Security configuration requirements vary from site to site. Some sites may mandate a policy that is stricter than the default policy, which is perfectly acceptable. This item is intended to ensure that any policies that exist on the system are activated.[^cis-policy]

# Remediation

```text
Run the following command to set all profiles to enforce mode: # aa-enforce /etc/apparmor.d/* OR Run the following command to set all profiles to complain mode: # aa-complain /etc/apparmor.d/* Note: Any unconfined processes may need to have a profile created or activated for them and then be restarted.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38535.
