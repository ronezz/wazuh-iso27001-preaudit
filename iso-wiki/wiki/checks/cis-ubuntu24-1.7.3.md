---
type: Check
title: 1.7.3 Ensure remote login warning banner is configured properly.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38539.
ids:
  cis: 1.7.3
  wazuh_check: 38539
  mitre_techniques:
  - T1018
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
content_sha256: b962f91e152708a43f83e3acbbd381dc259d7d73fa250bb6ad8e38ddcfccae58
---

# Description

The contents of the /etc/issue.net file are displayed to users prior to login for remote connections from configured services. Unix-based systems have typically displayed information about the OS release and patch level upon logging in to the system. This information can be useful to developers who are developing software for a particular OS platform. If mingetty(8) supports the following options, they display operating system information: \m - machine architecture \r - operating system release \s - operating system name \v - operating system version.[^cis-policy]

# Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place. Displaying OS and patch level information in login banners also has the side effect of providing detailed system information to attackers attempting to target specific exploits of a system. Authorized users can easily get this information by running the " uname -a " command once they have logged in.[^cis-policy]

# Remediation

```text
Edit the /etc/issue file with the appropriate contents according to your site policy, remove any instances of \m , \r , \s , \v or references to the OS platform # echo "Authorized uses only. All activity may be monitored and reported." > /etc/issue
```

# Mappings

- MITRE ATT&CK techniques: T1018, T1082, T1592, T1592.004

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38539.
