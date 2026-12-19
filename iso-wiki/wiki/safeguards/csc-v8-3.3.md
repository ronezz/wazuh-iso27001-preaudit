---
type: Safeguard
title: 3.3 Configure Data Access Control Lists
description: CIS Controls v8 safeguard 3.3 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '3.3'
  cis_control: '3'
  implementation_group: IG1
  iso27001:
  - A.5.10
  - A.5.15
  - A.8.3
  - A.8.4
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 31662832dab5f35378b03a13eb409a8fb29819c5e77add7d9fdb88377956ec9b
---

# Description

Configure data access control lists based on a user’s need to know. Apply data access control lists, also known as access permissions, to local and remote file systems, databases, and applications.[^cis-mapping]

# Classification

- CIS Control 3: Data Protection
- Implementation Group: IG1
- Asset type: Data
- Security function: Protect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.5.10](../iso27001/a-5.10.md) | Acceptable use of information and other associated assets | Subset | official |
| [A.5.15](../iso27001/a-5.15.md) | Access control | Subset | official |
| [A.8.3](../iso27001/a-8.3.md) | Information access restriction | Subset | official |
| [A.8.4](../iso27001/a-8.4.md) | Access to source code | Subset | official |

# Checks mapped to this safeguard

- [1.1.2.1 Ensure /tmp is a separate partition.](../checks/cis-ubuntu24-1.1.2.1.md)
- [1.1.2.2 Ensure nodev option set on /tmp partition.](../checks/cis-ubuntu24-1.1.2.2.md)
- [1.1.2.3 Ensure noexec option set on /tmp partition.](../checks/cis-ubuntu24-1.1.2.3.md)
- [1.1.2.4 Ensure nosuid option set on /tmp partition.](../checks/cis-ubuntu24-1.1.2.4.md)
- [1.1.3.1 Ensure separate partition exists for /var.](../checks/cis-ubuntu24-1.1.3.1.md)
- [1.1.3.2 Ensure nodev option set on /var partition.](../checks/cis-ubuntu24-1.1.3.2.md)
- [1.1.3.3 Ensure nosuid option set on /var partition.](../checks/cis-ubuntu24-1.1.3.3.md)
- [1.1.4.1 Ensure separate partition exists for /var/tmp.](../checks/cis-ubuntu24-1.1.4.1.md)
- [1.1.4.2 Ensure noexec option set on /var/tmp partition.](../checks/cis-ubuntu24-1.1.4.2.md)
- [1.1.4.3 Ensure nosuid option set on /var/tmp partition.](../checks/cis-ubuntu24-1.1.4.3.md)
- [1.1.4.4 Ensure nodev option set on /var/tmp partition.](../checks/cis-ubuntu24-1.1.4.4.md)
- [1.1.5.2 Ensure nodev option set on /var/log partition.](../checks/cis-ubuntu24-1.1.5.2.md)
- [1.1.5.3 Ensure noexec option set on /var/log partition.](../checks/cis-ubuntu24-1.1.5.3.md)
- [1.1.5.4 Ensure nosuid option set on /var/log partition.](../checks/cis-ubuntu24-1.1.5.4.md)
- [1.1.6.2 Ensure noexec option set on /var/log/audit partition.](../checks/cis-ubuntu24-1.1.6.2.md)
- [1.1.6.3 Ensure nodev option set on /var/log/audit partition.](../checks/cis-ubuntu24-1.1.6.3.md)
- [1.1.6.4 Ensure nosuid option set on /var/log/audit partition.](../checks/cis-ubuntu24-1.1.6.4.md)
- [1.1.7.1 Ensure separate partition exists for /home.](../checks/cis-ubuntu24-1.1.7.1.md)
- [1.1.7.2 Ensure nodev option set on /home partition.](../checks/cis-ubuntu24-1.1.7.2.md)
- [1.1.7.3 Ensure nosuid option set on /home partition.](../checks/cis-ubuntu24-1.1.7.3.md)
- [1.1.8.1 Ensure nodev option set on /dev/shm partition.](../checks/cis-ubuntu24-1.1.8.1.md)
- [1.1.8.2 Ensure noexec option set on /dev/shm partition.](../checks/cis-ubuntu24-1.1.8.2.md)
- [1.1.8.3 Ensure nosuid option set on /dev/shm partition.](../checks/cis-ubuntu24-1.1.8.3.md)
- [1.4.2 Ensure permissions on bootloader config are configured.](../checks/cis-ubuntu24-1.4.2.md)
- [1.6.1.1 Ensure AppArmor is installed.](../checks/cis-ubuntu24-1.6.1.1.md)
- [1.6.1.2 Ensure AppArmor is enabled in the bootloader configuration.](../checks/cis-ubuntu24-1.6.1.2.md)
- [1.6.1.3 Ensure all AppArmor Profiles are in enforce or complain mode.](../checks/cis-ubuntu24-1.6.1.3.md)
- [1.6.1.4 Ensure all AppArmor Profiles are enforcing.](../checks/cis-ubuntu24-1.6.1.4.md)
- [1.7.4 Ensure permissions on /etc/motd are configured.](../checks/cis-ubuntu24-1.7.4.md)
- [1.7.5 Ensure permissions on /etc/issue are configured.](../checks/cis-ubuntu24-1.7.5.md)
- [1.7.6 Ensure permissions on /etc/issue.net are configured.](../checks/cis-ubuntu24-1.7.6.md)
- [4.1.3.20 Ensure the audit configuration is immutable.](../checks/cis-ubuntu24-4.1.3.20.md)
- [4.1.4.3 Ensure only authorized groups are assigned ownership of audit log files.](../checks/cis-ubuntu24-4.1.4.3.md)
- [4.1.4.5 Ensure audit configuration files are 640 or more restrictive.](../checks/cis-ubuntu24-4.1.4.5.md)
- [4.1.4.6 Ensure audit configuration files are owned by root.](../checks/cis-ubuntu24-4.1.4.6.md)
- [4.1.4.7 Ensure audit configuration files belong to group root.](../checks/cis-ubuntu24-4.1.4.7.md)
- [4.1.4.8 Ensure audit tools are 755 or more restrictive.](../checks/cis-ubuntu24-4.1.4.8.md)
- [4.1.4.9 Ensure audit tools are owned by root.](../checks/cis-ubuntu24-4.1.4.9.md)
- [4.1.4.10 Ensure audit tools belong to group root.](../checks/cis-ubuntu24-4.1.4.10.md)
- [4.2.2.4 Ensure rsyslog default file permissions are configured.](../checks/cis-ubuntu24-4.2.2.4.md)
- [5.1.2 Ensure permissions on /etc/crontab are configured.](../checks/cis-ubuntu24-5.1.2.md)
- [5.1.3 Ensure permissions on /etc/cron.hourly are configured.](../checks/cis-ubuntu24-5.1.3.md)
- [5.1.4 Ensure permissions on /etc/cron.daily are configured.](../checks/cis-ubuntu24-5.1.4.md)
- [5.1.5 Ensure permissions on /etc/cron.weekly are configured.](../checks/cis-ubuntu24-5.1.5.md)
- [5.1.6 Ensure permissions on /etc/cron.monthly are configured.](../checks/cis-ubuntu24-5.1.6.md)
- [5.1.7 Ensure permissions on /etc/cron.d are configured.](../checks/cis-ubuntu24-5.1.7.md)
- [5.1.8 Ensure cron is restricted to authorized users.](../checks/cis-ubuntu24-5.1.8.md)
- [5.1.9 Ensure at is restricted to authorized users.](../checks/cis-ubuntu24-5.1.9.md)
- [5.2.1 Ensure permissions on /etc/ssh/sshd_config are configured.](../checks/cis-ubuntu24-5.2.1.md)
- [5.2.4 Ensure SSH access is limited.](../checks/cis-ubuntu24-5.2.4.md)
- [5.3.7 Ensure access to the su command is restricted.](../checks/cis-ubuntu24-5.3.7.md)
- [5.5.3 Ensure default group for the root account is GID 0.](../checks/cis-ubuntu24-5.5.3.md)
- [6.1.1 Ensure permissions on /etc/passwd are configured.](../checks/cis-ubuntu24-6.1.1.md)
- [6.1.2 Ensure permissions on /etc/passwd- are configured.](../checks/cis-ubuntu24-6.1.2.md)
- [6.1.3 Ensure permissions on /etc/group are configured.](../checks/cis-ubuntu24-6.1.3.md)
- [6.1.4 Ensure permissions on /etc/group- are configured.](../checks/cis-ubuntu24-6.1.4.md)
- [6.1.5 Ensure permissions on /etc/shadow are configured.](../checks/cis-ubuntu24-6.1.5.md)
- [6.1.6 Ensure permissions on /etc/shadow- are configured.](../checks/cis-ubuntu24-6.1.6.md)
- [6.1.7 Ensure permissions on /etc/gshadow are configured.](../checks/cis-ubuntu24-6.1.7.md)
- [6.1.8 Ensure permissions on /etc/gshadow- are configured.](../checks/cis-ubuntu24-6.1.8.md)
- [6.2.4 Ensure shadow group is empty.](../checks/cis-ubuntu24-6.2.4.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 3.3.
