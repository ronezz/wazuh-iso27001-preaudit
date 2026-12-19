---
type: Check
title: 4.1.2.3 Ensure system is disabled when audit logs are full.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38596.
ids:
  cis: 4.1.2.3
  wazuh_check: 38596
  cis_csc_v8:
  - '8.2'
  - '8.3'
  cis_csc_v7:
  - '6.4'
  mitre_techniques:
  - T1562
  - T1562.006
  mitre_tactics:
  - TA0005
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 5575c2aaf6a47b592c4a073dd32dddd1e848b710f9544fe840b9043cf52e4ac8
---

# Description

The auditd daemon can be configured to halt the system when the audit logs are full. The admin_space_left_action parameter tells the system what action to take when the system has detected that it is low on disk space. Valid values are ignore, syslog, suspend, single, and halt. ignore, the audit daemon does nothing Syslog, the audit daemon will issue a warning to syslog Suspend, the audit daemon will stop writing records to the disk single, the audit daemon will put the computer system in single user mode halt, the audit daemon will shutdown the system.[^cis-policy]

# Rationale

In high security contexts, the risk of detecting unauthorized access or nonrepudiation exceeds the benefit of the system's availability.[^cis-policy]

# Impact

If the admin_space_left_action parameter is set to halt the audit daemon will shutdown the system when the disk partition containing the audit logs becomes full.[^cis-policy]

# Remediation

```text
Set the following parameters in /etc/audit/auditd.conf: space_left_action = email action_mail_acct = root set admin_space_left_action to either halt or single in /etc/audit/auditd.conf. Example: admin_space_left_action = halt.
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md), [8.3](../safeguards/csc-v8-8.3.md)
- MITRE ATT&CK techniques: T1562, T1562.006

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38596.
