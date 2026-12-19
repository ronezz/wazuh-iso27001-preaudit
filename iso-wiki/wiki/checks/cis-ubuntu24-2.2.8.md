---
type: Check
title: 2.2.8 Ensure FTP Server is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38558.
ids:
  cis: 2.2.8
  wazuh_check: 38558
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
content_sha256: 9f6b8d09b69b76c3c664bce3bd9a2cddddd112e36ba220a74ca8f28cce30d4bb
---

# Description

The File Transfer Protocol (FTP) provides networked computers with the ability to transfer files.[^cis-policy]

# Rationale

FTP does not protect the confidentiality of data or authentication credentials. It is recommended SFTP be used if file transfer is required. Unless there is a need to run the system as a FTP server (for example, to allow anonymous downloads), it is recommended that the package be deleted to reduce the potential attack surface.[^cis-policy]

# Remediation

```text
Run the following command to remove vsftpd: # apt purge vsftpd Additional Information: Additional FTP servers also exist and should be audited.
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1210, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38558.
