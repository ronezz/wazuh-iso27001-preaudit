---
type: Check
title: 1.5.4 Ensure core dumps are restricted.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38532.
ids:
  cis: 1.5.4
  wazuh_check: 38532
  mitre_techniques:
  - T1005
  mitre_tactics:
  - TA0007
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 072b1a04a541ce6108be3293a8029e56e8d69c6a9796b654266a3b51a05a3231
---

# Description

A core dump is the memory of an executable program. It is generally used to determine why a program aborted. It can also be used to glean confidential information from a core file. The system provides the ability to set a soft limit for core dumps, but this can be overridden by the user.[^cis-policy]

# Rationale

Setting a hard limit on core dumps prevents users from overriding the soft variable. If core dumps are required, consider setting limits for user groups (see limits.conf(5) ). In addition, setting the fs.suid_dumpable variable to 0 will prevent setuid programs from dumping core.[^cis-policy]

# Remediation

```text
Add the following line to /etc/security/limits.conf or a /etc/security/limits.d/* file: * hard core 0 Set the following parameter in /etc/sysctl.conf or a /etc/sysctl.d/* file: fs.suid_dumpable = 0 Run the following command to set the active kernel parameter: # sysctl -w fs.suid_dumpable=0 IF systemd-coredump is installed: edit /etc/systemd/coredump.conf and add/modify the following lines: Storage=none ProcessSizeMax=0 Run the command: systemctl daemon-reload
```

# Mappings

- MITRE ATT&CK techniques: T1005

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38532.
