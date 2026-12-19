---
type: Check
title: 5.1.8 Ensure cron is restricted to authorized users.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38632.
ids:
  cis: 5.1.8
  wazuh_check: 38632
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
content_sha256: 7f6a41aff5659fa6ee1e97ac1c3351d4b0c98007f82824a53fca92041a085d55
---

# Description

Configure /etc/cron.allow to allow specific users to use this service. If /etc/cron.allow does not exist, then /etc/cron.deny is checked. Any user not specifically defined in this file is allowed to use cron. By removing the file, only users in /etc/cron.allow are allowed to use cron. Note: - Other methods, such as systemd timers, exist for scheduling jobs. If another method is used, cron should be removed, and the alternate method should be secured in accordance with local site policy - Even though a given user is not listed in cron.allow, cron jobs can still be run as that user - The cron.allow file only controls administrative access to the crontab command for scheduling and modifying cron jobs.[^cis-policy]

# Rationale

On many systems, only the system administrator is authorized to schedule cron jobs. Using the cron.allow file to control who can run cron jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.[^cis-policy]

# Remediation

```text
Run the following commands to remove /etc/cron.deny: # rm /etc/cron.deny Run the following command to create /etc/cron.allow # touch /etc/cron.allow Run the following commands to set permissions and ownership for /etc/cron.allow: # chmod g-wx,o-rwx /etc/cron.allow # chown root:root /etc/cron.allow.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1053, T1053.003
- MITRE ATT&CK mitigations: M1018

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38632.
