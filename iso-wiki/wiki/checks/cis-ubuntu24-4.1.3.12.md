---
type: Check
title: 4.1.3.12 Ensure login and logout events are collected.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38603.
ids:
  cis: 4.1.3.12
  wazuh_check: 38603
  cis_csc_v8:
  - '8.5'
  cis_csc_v7:
  - '4.9'
  - '16.11'
  - '16.13'
  mitre_techniques:
  - T1562
  - T1562.006
  mitre_tactics:
  - TA0001
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: a40df29d7a5e11b70f536b6d05cdbd54dba407253f86f258c1801175eea008e1
---

# Description

Monitor login and logout events. The parameters below track changes to files associated with login/logout events. /var/log/lastlog - maintain records of the last time a user successfully logged in. /var/run/faillock - directory maintains records of login failures via the pam_faillock module.[^cis-policy]

# Rationale

Monitoring login/logout events could provide a system administrator with information associated with brute force attacks against user logins.[^cis-policy]

# Remediation

```text
Edit or create a file in the /etc/audit/rules.d/ directory, ending in .rules extension, with the relevant rules to monitor login and logout events. Example: # printf " -w /var/log/lastlog -p wa -k logins -w /var/run/faillock -p wa -k logins " >> /etc/audit/rules.d/50-login.rules Merge and load the rules into active configuration: # augenrules --load Check if reboot is required. # if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\ "; fi. Additional Information: Potential reboot required If the auditing configuration is locked (-e 2), then augenrules will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration. System call structure For performance (man 7 audit.rules) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.
```

# Mappings

- CIS Controls v8: [8.5](../safeguards/csc-v8-8.5.md)
- MITRE ATT&CK techniques: T1562, T1562.006

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38603.
