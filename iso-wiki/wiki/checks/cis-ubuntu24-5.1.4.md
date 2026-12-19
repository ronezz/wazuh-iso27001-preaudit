---
type: Check
title: 5.1.4 Ensure permissions on /etc/cron.daily are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38628.
ids:
  cis: 5.1.4
  wazuh_check: 38628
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
content_sha256: 90a05a5e78a9583d6cb83bf605fda6903706ca63d44618e386def2a05d995f26
---

# Description

The /etc/cron.daily directory contains system cron jobs that need to run on a daily basis. The files in this directory cannot be manipulated by the crontab command, but are instead edited by system administrators using a text editor. The commands below restrict read/write and search access to user and group root, preventing regular users from accessing this directory. Note: Other methods, such as systemd timers, exist for scheduling jobs. If another method is used, cron should be removed, and the alternate method should be secured in accordance with local site policy.[^cis-policy]

# Rationale

Granting write access to this directory for non-privileged users could provide them the means for gaining unauthorized elevated privileges. Granting read access to this directory could give an unprivileged user insight in how to gain elevated privileges or circumvent auditing controls.[^cis-policy]

# Remediation

```text
Run the following commands to set ownership and permissions on the /etc/cron.daily directory: # chown root:root /etc/cron.daily/ # chmod og-rwx /etc/cron.daily/
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1053, T1053.003
- MITRE ATT&CK mitigations: M1018

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38628.
