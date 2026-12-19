---
type: Check
title: 5.5.1.3 Ensure password expiration warning days is 7 or more.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38667.
ids:
  cis: 5.5.1.3
  wazuh_check: 38667
  cis_csc_v8:
  - '5.2'
  cis_csc_v7:
  - '4.4'
  mitre_tactics:
  - TA0006
  mitre_mitigations:
  - M1027
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 12912c09cd6cafb5c3d09a344d71a1a575e92cabd339f34b467eaef810058a16
---

# Description

The PASS_WARN_AGE parameter in /etc/login.defs allows an administrator to notify users that their password will expire in a defined number of days. It is recommended that the PASS_WARN_AGE parameter be set to 7 or more days.[^cis-policy]

# Rationale

Providing an advance warning that a password will be expiring gives users time to think of a secure password. Users caught unaware may choose a simple password or write it down where it may be discovered.[^cis-policy]

# Remediation

```text
Set the PASS_WARN_AGE parameter to 7 in /etc/login.defs : PASS_WARN_AGE 7 Modify user parameters for all users with a password set to match: # chage --warndays 7 <user>
```

# Mappings

- CIS Controls v8: [5.2](../safeguards/csc-v8-5.2.md)
- MITRE ATT&CK mitigations: M1027

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38667.
