---
type: Check
title: 4.1.3.11 Ensure session initiation information is collected.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38602.
ids:
  cis: 4.1.3.11
  wazuh_check: 38602
  cis_csc_v8:
  - '8.5'
  cis_csc_v7:
  - '4.9'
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
content_sha256: 3ccc72f791a546e05ee1e1f3ba67a0ee96f2711e8a16766f9ef81bfae92a8020
---

# Description

Monitor session initiation events. The parameters in this section track changes to the files associated with session events. /var/run/utmp - tracks all currently logged in users. /var/log/wtmp - file tracks logins, logouts, shutdown, and reboot events. /var/log/btmp - keeps track of failed login attempts and can be read by entering the command /usr/bin/last -f /var/log/btmp. All audit records will be tagged with the identifier "session.".[^cis-policy]

# Rationale

Monitoring these files for changes could alert a system administrator to logins occurring at unusual hours, which could indicate intruder activity (i.e. a user logging in at a time when they do not normally log in).[^cis-policy]

# Remediation

```text
Edit or create a file in the /etc/audit/rules.d/ directory, ending in .rules extension, with the relevant rules to monitor session initiation information. Example: # printf " -w /var/run/utmp -p wa -k session -w /var/log/wtmp -p wa -k session -w /var/log/btmp -p wa -k session " >> /etc/audit/rules.d/50-session.rules Merge and load the rules into active configuration: # augenrules --load Check if reboot is required. # if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\ "; fi Additional Information: Potential reboot required If the auditing configuration is locked (-e 2), then augenrules will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration. System call structure For performance (man 7 audit.rules) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.
```

# Mappings

- CIS Controls v8: [8.5](../safeguards/csc-v8-8.5.md)
- MITRE ATT&CK techniques: T1562, T1562.006

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38602.
