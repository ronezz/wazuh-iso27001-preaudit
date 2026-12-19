---
type: Check
title: 5.1.2 Ensure permissions on /etc/crontab are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38626.
ids:
  cis: 5.1.2
  wazuh_check: 38626
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1053
  - T1053.003
  mitre_tactics:
  - TA0002
  - TA0007
  mitre_mitigations:
  - M1018
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 3d811cd97176e731158e2906e8b1b3236d45103e8d8af4f825054edc85e1cc58
---

# Description

The /etc/crontab file is used by cron to control its own jobs. The commands in this item make sure that root is the user and group owner of the file and that only the owner can access the file. Note: Other methods, such as systemd timers, exist for scheduling jobs. If another method is used, cron should be removed, and the alternate method should be secured in accordance with local site policy.[^cis-policy]

# Rationale

This file contains information on what system jobs are run by cron. Write access to these files could provide unprivileged users with the ability to elevate their privileges. Read access to these files could provide users with the ability to gain insight on system jobs that run on the system and could provide them a way to gain unauthorized privileged access.[^cis-policy]

# Remediation

```text
Run the following commands to set ownership and permissions on /etc/crontab : # chown root:root /etc/crontab # chmod og-rwx /etc/crontab
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1053, T1053.003
- MITRE ATT&CK mitigations: M1018

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38626.
