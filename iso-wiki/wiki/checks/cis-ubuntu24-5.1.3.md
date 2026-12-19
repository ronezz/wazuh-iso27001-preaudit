---
type: Check
title: 5.1.3 Ensure permissions on /etc/cron.hourly are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38627.
ids:
  cis: 5.1.3
  wazuh_check: 38627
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
content_sha256: 80b11a0117a0b491bf2c7d8501a7ffa9441fc5e80cc80e1c33b9edee51d2b2f3
---

# Description

This directory contains system cron jobs that need to run on an hourly basis. The files in this directory cannot be manipulated by the crontab command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory. Note: Other methods, such as systemd timers, exist for scheduling jobs. If another method is used, cron should be removed, and the alternate method should be secured in accordance with local site policy.[^cis-policy]

# Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.[^cis-policy]

# Remediation

```text
Run the following commands to set ownership and permissions on the /etc/cron.hourly directory: # chown root:root /etc/cron.hourly/ # chmod og-rwx /etc/cron.hourly
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1053, T1053.003
- MITRE ATT&CK mitigations: M1018

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38627.
