---
type: Check
title: 4.2.1.3 Ensure journald is configured to compress large log files.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38617.
ids:
  cis: 4.2.1.3
  wazuh_check: 38617
  cis_csc_v8:
  - '8.2'
  - '8.3'
  cis_csc_v7:
  - '6.2'
  - '6.3'
  - '6.4'
  mitre_techniques:
  - T1562
  - T1562.002
  mitre_tactics:
  - TA0040
  mitre_mitigations:
  - M1053
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 3784d4057cc7ffdb73858f623d0aa3276ff2b9fc5ea928caece84071728449f9
---

# Description

The journald system includes the capability of compressing overly large files to avoid filling up the system with logs or making the logs unmanageably large.[^cis-policy]

# Rationale

Uncompressed large files may unexpectedly fill a filesystem leading to resource unavailability. Compressing logs prior to write can prevent sudden, unexpected filesystem impacts.[^cis-policy]

# Remediation

```text
Edit the /etc/systemd/journald.conf file and add the following line: Compress=yes Restart the service: # systemctl restart systemd-journald Additional Information: The main configuration file /etc/systemd/journald.conf is read before any of the custom *.conf files. If there are custom configs present, they override the main configuration parameters. It is possible to change the default threshold of 512 bytes per object before compression is used.
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md), [8.3](../safeguards/csc-v8-8.3.md)
- MITRE ATT&CK techniques: T1562, T1562.002
- MITRE ATT&CK mitigations: M1053

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38617.
