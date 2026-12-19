---
type: Check
title: 1.7.1 Ensure message of the day is configured properly.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38537.
ids:
  cis: 1.7.1
  wazuh_check: 38537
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
content_sha256: 9b3c9b32820b1d1300c2787628ef4de6696ccb09e8bb7d113bc8549158332667
---

# Description

The contents of the /etc/motd file are displayed to users after login and function as a message of the day for authenticated users. Unix-based systems have typically displayed information about the OS release and patch level upon logging in to the system. This information can be useful to developers who are developing software for a particular OS platform. If mingetty(8) supports the following options, they display operating system information: \m - machine architecture \r - operating system release \s - operating system name \v - operating system version.[^cis-policy]

# Rationale

Warning messages inform users who are attempting to login to the system of their legal status regarding the system and must include the name of the organization that owns the system and any monitoring policies that are in place. Displaying OS and patch level information in login banners also has the side effect of providing detailed system information to attackers attempting to target specific exploits of a system. Authorized users can easily get this information by running the " uname -a " command once they have logged in.[^cis-policy]

# Remediation

```text
Edit the /etc/motd file with the appropriate contents according to your site policy, remove any instances of \m , \r , \s , \v or references to the OS platform OR if the motd is not used, this file can be removed. Run the following command to remove the motd file: # rm /etc/motd
```

# Mappings

- MITRE ATT&CK techniques: T1082, T1592, T1592.004

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38537.
