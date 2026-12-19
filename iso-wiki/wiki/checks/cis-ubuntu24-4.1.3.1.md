---
type: Check
title: 4.1.3.1 Ensure changes to system administration scope (sudoers) is collected.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38597.
ids:
  cis: 4.1.3.1
  wazuh_check: 38597
  cis_csc_v8:
  - '8.5'
  cis_csc_v7:
  - '4.8'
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
content_sha256: 45ec5dba587c4214da657a5aa24b3ddb5b7a07e131974681ea16e34bbaca62db
---

# Description

Monitor scope changes for system administrators. If the system has been properly configured to force system administrators to log in as themselves first and then use the sudo command to execute privileged commands, it is possible to monitor changes in scope. The file /etc/sudoers will be written to when the file or its attributes have changed. The audit records will be tagged with the identifier "scope.". Note: Reloading the auditd config to set active settings requires the auditd service to be restarted, and may require a system reboot.[^cis-policy]

# Rationale

Changes in the /etc/sudoers and /etc/sudoers.d files can indicate that an unauthorized change has been made to the scope of system administrator activity.[^cis-policy]

# Remediation

```text
Edit or create a file in the /etc/audit/rules.d/ directory, ending in .rules extension, with the relevant rules to monitor scope changes for system administrators. Example: # printf " -w /etc/sudoers -p wa -k scope -w /etc/sudoers.d -p wa -k scope " >> /etc/audit/rules.d/50-scope.rules Merge and load the rules into active configuration: # augenrules --load Check if reboot is required. # if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\n"; fi Additional Information: Potential reboot required If the auditing configuration is locked (-e 2), then augenrules will not warn in any way that rules could not be loaded into the running configuration. A system reboot will be required to load the rules into the running configuration. System call structure For performance (man 7 audit.rules) reasons it is preferable to have all the system calls on one line. However, your configuration may have them on one line each or some other combination. This is important to understand for both the auditing and remediation sections as the examples given are optimized for performance as per the man page.
```

# Mappings

- CIS Controls v8: [8.5](../safeguards/csc-v8-8.5.md)
- MITRE ATT&CK techniques: T1562, T1562.006
- MITRE ATT&CK mitigations: M1047

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38597.
