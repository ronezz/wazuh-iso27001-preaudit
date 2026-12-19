---
type: Check
title: 1.1.6.1 Ensure separate partition exists for /var/log/audit.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38515.
ids:
  cis: 1.1.6.1
  wazuh_check: 38515
  cis_csc_v8:
  - '8.3'
  cis_csc_v7:
  - '6.4'
  mitre_techniques:
  - T1499
  - T1499.001
  mitre_tactics:
  - TA0005
  mitre_mitigations:
  - M1022
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: d46cbfee2293db08ad4454fc907eef51c386b2496a2655b8c67b646ca3028858
---

# Description

The auditing daemon, auditd, stores log data in the /var/log/audit directory.[^cis-policy]

# Rationale

The reasoning for mounting /var/log/audit on a separate partition is as follow. Protection from resource exhaustion The default installation only creates a single / partition. Since the /var/log/audit directory contain the audit.log file that can grow quite large, there is a risk of resource exhaustion. It will essentially have the whole disk available to fill up and impact the system as a whole. In addition, other operations on the system could fill up the disk unrelated to /var/log/audit and cause auditd to trigger it's space_left_action as the disk is full. See man auditd.conf for details. Fine grained control over the mount Configuring /var/log/audit as its own file system allows an administrator to set additional mount options such as noexec/nosuid/nodev. These options limits an attackers ability to create exploits on the system. Other options allow for specific behavior. See man mount for exact details regarding filesystem-independent and filesystem-specific options. Protection of audit data As /var/log/audit contains audit logs, care should be taken to ensure the security and integrity of the data and mount point.[^cis-policy]

# Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.[^cis-policy]

# Remediation

```text
For new installations, during installation create a custom partition setup and specify a separate partition for /var/log/audit. For systems that were previously installed, create a new partition and configure /etc/fstab as appropriate.
```

# Mappings

- CIS Controls v8: [8.3](../safeguards/csc-v8-8.3.md)
- MITRE ATT&CK techniques: T1499, T1499.001
- MITRE ATT&CK mitigations: M1022

# References

- http://tldp.org/HOWTO/LVM-HOWTO/

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38515.
