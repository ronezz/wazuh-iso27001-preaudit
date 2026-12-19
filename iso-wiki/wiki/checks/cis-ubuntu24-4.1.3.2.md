---
type: Check
title: 4.1.3.2 Ensure actions as another user are always logged.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38598.
ids:
  cis: 4.1.3.2
  wazuh_check: 38598
  cis_csc_v8:
  - '8.5'
  cis_csc_v7:
  - '4.9'
  mitre_techniques:
  - T1562
  - T1562.006
  mitre_tactics:
  - TA0004
  mitre_mitigations:
  - M1047
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 3630d0d3e4ff18d4790c2f2ee85b0c42fc5602305f99c1d7c2e0ca3921aade5b
---

# Description

sudo provides users with temporary elevated privileges to perform operations, either as the superuser or another user.[^cis-policy]

# Rationale

Creating an audit log of users with temporary elevated privileges and the operation(s) they performed is essential to reporting. Administrators will want to correlate the events written to the audit trail with the records written to sudo's logfile to verify if unauthorized commands have been executed.[^cis-policy]

# Remediation

```text
Create audit rules Edit or create a file in the /etc/audit/rules.d/ directory, ending in .rules extension, with the relevant rules to monitor elevated privileges. 64 Bit systems Example: # printf " -a always,exit -F arch=b64 -C euid!=uid -F auid!=unset -S execve -k user_emulation -a always,exit -F arch=b32 -C euid!=uid -F auid!=unset -S execve -k user_emulation " >> /etc/audit/rules.d/50-user_emulation.rules Load audit rules Merge and load the rules into active configuration: # augenrules --load Check if reboot is required. # if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules "; fi 32 Bit systems Follow the same procedures as for 64 bit systems and ignore any entries with b64. Additional Information: Potential reboot required If the auditing configuration is locked (-e 2), then augenrules will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration. System call structure For performance (man 7 audit.rules) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.
```

# Mappings

- CIS Controls v8: [8.5](../safeguards/csc-v8-8.5.md)
- MITRE ATT&CK techniques: T1562, T1562.006
- MITRE ATT&CK mitigations: M1047

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38598.
