---
type: Check
title: 2.2.10 Ensure IMAP and POP3 server are not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38560.
ids:
  cis: 2.2.10
  wazuh_check: 38560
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
content_sha256: 0bb3e264bfe922e694e1f51fdf837fcb37f881876d804742a2c050442381e0fd
---

# Description

dovecot-imapd and dovecot-pop3d are an open source IMAP and POP3 server for Linux based systems.[^cis-policy]

# Rationale

Unless POP3 and/or IMAP servers are to be provided by this system, it is recommended that the package be removed to reduce the potential attack surface.[^cis-policy]

# Remediation

```text
Run one of the following commands to remove dovecot-imapd and dovecot-pop3d: # apt purge dovecot-imapd dovecot-pop3d Additional Information: Several IMAP/POP3 servers exist and can use other service names. courier-imap and cyrus-imap are example services that provide a mail server. These and other services should also be audited.
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1210, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38560.
