---
type: Check
title: 5.1.9 Ensure at is restricted to authorized users.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38633.
ids:
  cis: 5.1.9
  wazuh_check: 38633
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
content_sha256: 233837fd22a828c5575e1b9807899943b7b42b9794425281e16b7e7baf138210
---

# Description

Configure /etc/cron.allow to allow specific users to use this service. If /etc/cron.allow does not exist, then /etc/cron.deny is checked. Any user not specifically defined in this file is allowed to use cron. By removing the file, only users in /etc/cron.allow are allowed to use cron. Note: - Other methods, such as systemd timers, exist for scheduling jobs. If another method is used, cron should be removed, and the alternate method should be secured in accordance with local site policy. - Even though a given user is not listed in cron.allow, cron jobs can still be run as that user. - The cron.allow file only controls administrative access to the crontab command for scheduling and modifying cron job.[^cis-policy]

# Rationale

On many systems, only the system administrator is authorized to schedule at jobs. Using the at.allow file to control who can run at jobs enforces this policy. It is easier to manage an allow list than a deny list. In a deny list, you could potentially add a user ID to the system and forget to add it to the deny files.[^cis-policy]

# Remediation

```text
Run the following commands to remove /etc/at.deny: # rm /etc/at.deny Run the following command to create /etc/at.allow # touch /etc/at.allow Run the following commands to set permissions and ownership for /etc/at.allow: # chmod g-wx,o-rwx /etc/at.allow # chown root:root /etc/at.allow.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1053, T1053.003
- MITRE ATT&CK mitigations: M1018

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38633.
