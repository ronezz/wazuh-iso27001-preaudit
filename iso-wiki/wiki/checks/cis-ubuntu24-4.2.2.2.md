---
type: Check
title: 4.2.2.2 Ensure rsyslog service is enabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38621.
ids:
  cis: 4.2.2.2
  wazuh_check: 38621
  cis_csc_v8:
  - '8.2'
  cis_csc_v7:
  - '6.2'
  - '6.3'
  mitre_techniques:
  - T1070
  - T1070.002
  - T1562
  - T1562.001
  mitre_tactics:
  - TA0005
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 9cb3e5d77b665435d6ba6439b81062be4b2bc4b446b9d8b38dc4c7ae9ea56380
---

# Description

Once the rsyslog package is installed, ensure that the service is enabled.[^cis-policy]

# Rationale

If the rsyslog service is not enabled to start on boot, the system will not capture logging events.[^cis-policy]

# Remediation

```text
Run the following command to enable rsyslog: # systemctl --now enable rsyslog
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1562, T1562.001

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38621.
