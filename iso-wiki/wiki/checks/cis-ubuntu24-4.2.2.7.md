---
type: Check
title: 4.2.2.7 Ensure rsyslog is not configured to receive logs from a remote client.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38624.
ids:
  cis: 4.2.2.7
  wazuh_check: 38624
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
  - TA0005
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 676c778feafb96bb81d67d2812ad1ac1be33988222e402ad6880b9e6b81d09d9
---

# Description

RSyslog supports the ability to receive messages from remote hosts, thus acting as a log server. Clients should not receive data from other hosts.[^cis-policy]

# Rationale

If a client is configured to also receive data, thus turning it into a server, the client system is acting outside it's operational boundary.[^cis-policy]

# Remediation

```text
Should there be any active log server configuration found in the auditing section, modify those file and remove the specific lines highlighted by the audit. Ensure none of the following entries are present in any of /etc/rsyslog.conf or /etc/rsyslog.d/*.conf. Old format $ModLoad imtcp $InputTCPServerRun New format module(load="imtcp") input(type="imtcp" port="514") Restart the service: # systemctl restart rsyslog
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md), [8.2](../safeguards/csc-v8-8.2.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1562, T1562.006

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38624.
