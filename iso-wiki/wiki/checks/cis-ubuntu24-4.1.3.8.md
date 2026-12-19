---
type: Check
title: 4.1.3.8 Ensure events that modify user/group information are collected.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38601.
ids:
  cis: 4.1.3.8
  wazuh_check: 38601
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
content_sha256: d26543b1dd9b499969107ed7470e2bdb5bed30529d9d86939391f2a5abc5b4e4
---

# Description

Record events affecting the modification of user or group information, including that of passwords and old passwords if in use. /etc/group - system groups /etc/passwd - system users /etc/gshadow - encrypted password for each group /etc/shadow - system user passwords /etc/security/opasswd - storage of old passwords if the relevant PAM module is in use The parameters in this section will watch the files to see if they have been opened for write or have had attribute changes (e.g. permissions) and tag them with the identifier "identity" in the audit log file.[^cis-policy]

# Rationale

Unexpected changes to these files could be an indication that the system has been compromised and that an unauthorized user is attempting to hide their activities or compromise additional accounts.[^cis-policy]

# Remediation

```text
Edit or create a file in the /etc/audit/rules.d/ directory, ending in .rules extension, with the relevant rules to monitor events that modify user/group information. Example: # printf " -w /etc/group -p wa -k identity -w /etc/passwd -p wa -k identity -w /etc/gshadow -p wa -k identity -w /etc/shadow -p wa -k identity -w /etc/security/opasswd -p wa -k identity " >> /etc/audit/rules.d/50-identity.rules Merge and load the rules into active configuration: # augenrules --load Check if reboot is required. # if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\ "; fi.
```

# Mappings

- CIS Controls v8: [8.5](../safeguards/csc-v8-8.5.md)
- MITRE ATT&CK techniques: T1562, T1562.006
- MITRE ATT&CK mitigations: M1047

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38601.
