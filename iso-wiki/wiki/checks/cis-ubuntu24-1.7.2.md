---
type: Check
title: 1.7.2 Ensure local login warning banner is configured properly.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38538.
ids:
  cis: 1.7.2
  wazuh_check: 38538
  mitre_techniques:
  - T1082
  - T1592
  - T1592.004
  mitre_tactics:
  - TA0007
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: c121ffbc3f3ae5dddf91d2733060c000fa4a751b9e3e28b3cedc39ec8df05265
---

# Description

The contents of the /etc/issue file are displayed to users prior to login for local terminals. Unix-based systems have typically displayed information about the OS release and patch level upon logging in to the system. This information can be useful to developers who are developing software for a particular OS platform. If mingetty(8) supports the following options, they display operating system information: \m - machine architecture \r - operating system release \s - operating system name \v - operating system version - or the operating system's name.[^cis-policy]

# Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place. Displaying OS and patch level information in login banners also has the side effect of providing detailed system information to attackers attempting to target specific exploits of a system. Authorized users can easily get this information by running the " uname -a " command once they have logged in.[^cis-policy]

# Remediation

```text
Edit the /etc/issue file with the appropriate contents according to your site policy, remove any instances of \m , \r , \s , \v or references to the OS platform # echo "Authorized uses only. All activity may be monitored and reported." > /etc/issue.
```

# Mappings

- MITRE ATT&CK techniques: T1082, T1592, T1592.004

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38538.
