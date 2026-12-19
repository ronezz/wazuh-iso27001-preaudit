---
type: Safeguard
title: 8.2 Collect Audit Logs
description: CIS Controls v8 safeguard 8.2 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '8.2'
  cis_control: '8'
  implementation_group: IG1
  iso27001:
  - A.8.15
  - A.8.20
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 6c1ad945685faf0358276969fa42807e4c8e79e71b3342a645c549b62ded30f0
---

# Description

Collect audit logs. Ensure that logging, per the enterprise’s audit log management process, has been enabled across enterprise assets.[^cis-mapping]

# Classification

- CIS Control 8: Audit Log Management
- Implementation Group: IG1
- Asset type: Network
- Security function: Detect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.8.15](../iso27001/a-8.15.md) | Logging | Subset | official |
| [A.8.20](../iso27001/a-8.20.md) | Networks security | Subset | official |

# Checks mapped to this safeguard

- [4.1.1.2 Ensure auditd service is enabled and active.](../checks/cis-ubuntu24-4.1.1.2.md)
- [4.1.1.3 Ensure auditing for processes that start prior to auditd is enabled.](../checks/cis-ubuntu24-4.1.1.3.md)
- [4.1.1.4 Ensure audit_backlog_limit is sufficient.](../checks/cis-ubuntu24-4.1.1.4.md)
- [4.1.2.3 Ensure system is disabled when audit logs are full.](../checks/cis-ubuntu24-4.1.2.3.md)
- [4.2.1.1.1 Ensure systemd-journal-remote is installed.](../checks/cis-ubuntu24-4.2.1.1.1.md)
- [4.2.1.1.4 Ensure journald is not configured to recieve logs from a remote client.](../checks/cis-ubuntu24-4.2.1.1.4.md)
- [4.2.1.2 Ensure journald service is enabled.](../checks/cis-ubuntu24-4.2.1.2.md)
- [4.2.1.3 Ensure journald is configured to compress large log files.](../checks/cis-ubuntu24-4.2.1.3.md)
- [4.2.1.4 Ensure journald is configured to write logfiles to persistent disk.](../checks/cis-ubuntu24-4.2.1.4.md)
- [4.2.1.5 Ensure journald is not configured to send logs to rsyslog.](../checks/cis-ubuntu24-4.2.1.5.md)
- [4.2.2.1 Ensure rsyslog is installed.](../checks/cis-ubuntu24-4.2.2.1.md)
- [4.2.2.2 Ensure rsyslog service is enabled.](../checks/cis-ubuntu24-4.2.2.2.md)
- [4.2.2.3 Ensure journald is configured to send logs to rsyslog.](../checks/cis-ubuntu24-4.2.2.3.md)
- [4.2.2.4 Ensure rsyslog default file permissions are configured.](../checks/cis-ubuntu24-4.2.2.4.md)
- [4.2.2.7 Ensure rsyslog is not configured to receive logs from a remote client.](../checks/cis-ubuntu24-4.2.2.7.md)
- [5.2.5 Ensure SSH LogLevel is appropriate.](../checks/cis-ubuntu24-5.2.5.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 8.2.
