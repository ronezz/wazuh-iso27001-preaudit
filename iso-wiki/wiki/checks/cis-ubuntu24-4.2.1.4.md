---
type: Check
title: 4.2.1.4 Ensure journald is configured to write logfiles to persistent disk.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38618.
ids:
  cis: 4.2.1.4
  wazuh_check: 38618
  cis_csc_v8:
  - '8.2'
  cis_csc_v7:
  - '6.2'
  - '6.3'
  mitre_techniques:
  - T1070
  - T1070.002
  - T1562
  - T1562.006
  mitre_tactics:
  - TA0005
  mitre_mitigations:
  - M1022
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 05c42cb71244664d4343e771019f28db666d82befcbddb99003e937b84693e09
---

# Description

Data from journald may be stored in volatile memory or persisted locally on the server. Logs in memory will be lost upon a system reboot. By persisting logs to local disk on the server they are protected from loss due to a reboot.[^cis-policy]

# Rationale

Writing log data to disk will provide the ability to forensically reconstruct events which may have impacted the operations or security of a system even after a system crash or reboot.[^cis-policy]

# Remediation

```text
Edit the /etc/systemd/journald.conf file and add the following line: Storage=persistent Restart the service: # systemctl restart systemd-journald Additional Information: The main configuration file /etc/systemd/journald.conf is read before any of the custom *.conf files. If there are custom configs present, they override the main configuration parameters.
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1562, T1562.006
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38618.
