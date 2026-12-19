---
type: Check
title: 4.1.4.3 Ensure only authorized groups are assigned ownership of audit log files.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38606.
ids:
  cis: 4.1.4.3
  wazuh_check: 38606
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1070
  - T1070.002
  - T1083
  mitre_tactics:
  - TA0007
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: ece9cc02dfbd71af880ab86f70b0ee094ad90a70ba6304cd5ea60463938ef28b
---

# Description

Audit log files contain information about the system and system activity.[^cis-policy]

# Rationale

Access to audit records can reveal system and configuration data to attackers, potentially compromising its confidentiality.[^cis-policy]

# Remediation

```text
Run the following command to configure the audit log files to be owned by adm group: # find $(dirname $(awk -F"=" '/^\s*log_file\s*=\s*/ {print $2}' /etc/audit/auditd.conf | xargs)) -type f \( ! -group adm -a ! -group root \) -exec chgrp adm {} + Run the following command to configure the audit log files to be owned by the adm group: # chgrp adm /var/log/audit/ Run the following command to set the log_group parameter in the audit configuration file to log_group = adm: # sed -ri 's/^\s*#?\s*log_group\s*=\s*\S+(\s*#.*)?.*$/log_group = adm\1/' /etc/audit/auditd.conf Run the following command to restart the audit daemon to reload the configuration file: # systemctl restart auditd
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1083

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38606.
