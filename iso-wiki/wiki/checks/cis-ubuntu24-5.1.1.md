---
type: Check
title: 5.1.1 Ensure cron daemon is enabled and running.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38625.
ids:
  cis: 5.1.1
  wazuh_check: 38625
  mitre_techniques:
  - T1562
  mitre_tactics:
  - TA0005
  mitre_mitigations:
  - M1018
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 73a705d53ff971fe37d0054b737bb2e0825d9119698afa220be90bb6eacc91e8
---

# Description

The cron daemon is used to execute batch jobs on the system. Note: Other methods, such as systemd timers, exist for scheduling jobs. If another method is used, cron should be removed, and the alternate method should be secured in accordance with local site policy.[^cis-policy]

# Rationale

While there may not be user jobs that need to be run on the system, the system does have maintenance jobs that may include security monitoring that have to run, and cron is used to execute them.[^cis-policy]

# Remediation

```text
Run the following command to enable and start cron: # systemctl --now enable cron
```

# Mappings

- MITRE ATT&CK techniques: T1562
- MITRE ATT&CK mitigations: M1018

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38625.
