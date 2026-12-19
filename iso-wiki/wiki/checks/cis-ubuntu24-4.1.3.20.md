---
type: Check
title: 4.1.3.20 Ensure the audit configuration is immutable.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38605.
ids:
  cis: 4.1.3.20
  wazuh_check: 38605
  cis_csc_v8:
  - '3.3'
  - '8.5'
  cis_csc_v7:
  - '6.2'
  - '6.3'
  mitre_techniques:
  - T1562
  - T1562.001
  mitre_tactics:
  - TA0005
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 467aa0abdc99cd057f003a304b94aee45777fb3af65b0468e071365db78dd442
---

# Description

Set system audit so that audit rules cannot be modified with auditctl . Setting the flag "-e 2" forces audit to be put in immutable mode. Audit changes can only be made on system reboot. Note: This setting will require the system to be rebooted to update the active auditd configuration settings.[^cis-policy]

# Rationale

In immutable mode, unauthorized users cannot execute changes to the audit system to potentially hide malicious activity and then put the audit rules back. Users would most likely notice a system reboot and that could alert administrators of an attempt to make unauthorized audit changes.[^cis-policy]

# Remediation

```text
Edit or create the file /etc/audit/rules.d/99-finalize.rules and add the line -e 2 at the end of the file: Example: # printf -- "-e 2 " >> /etc/audit/rules.d/99-finalize.rules Load audit rules Merge and load the rules into active configuration: # augenrules --load Check if reboot is required. # if [[ $(auditctl -s | grep "enabled") =~ "2" ]]; then printf "Reboot required to load rules\ "; fi Additional Information: NIST SP 800-53 Rev. 5: AC-3 AU-3 AU-3(1) MP-2
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md), [8.5](../safeguards/csc-v8-8.5.md)
- MITRE ATT&CK techniques: T1562, T1562.001

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38605.
