---
type: Check
title: 4.2.1.1.4 Ensure journald is not configured to recieve logs from a remote client.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38615.
ids:
  cis: 4.2.1.1.4
  wazuh_check: 38615
  cis_csc_v8:
  - '4.8'
  - '8.2'
  cis_csc_v7:
  - '6.2'
  - '6.3'
  - '9.2'
  mitre_techniques:
  - T1070
  - T1070.002
  - T1562
  - T1562.006
  mitre_tactics:
  - TA0040
  mitre_mitigations:
  - M1029
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: f23464f1206205e905dfc3b08d13372561addfa366642325a280754afed3bba0
---

# Description

Journald supports the ability to receive messages from remote hosts, thus acting as a log server. Clients should not receive data from other hosts. NOTE: The same package, systemd-journal-remote, is used for both sending logs to remote hosts and receiving incoming logs. With regards to receiving logs, there are two services; systemd-journalremote.socket and systemd-journal-remote.service.[^cis-policy]

# Rationale

If a client is configured to also receive data, thus turning it into a server, the client system is acting outside it's operational boundary.[^cis-policy]

# Remediation

```text
Run the following command to disable systemd-journal-remote.socket: # systemctl --now disable systemd-journal-remote.socket
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md), [8.2](../safeguards/csc-v8-8.2.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1562, T1562.006
- MITRE ATT&CK mitigations: M1029

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38615.
