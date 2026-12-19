---
type: Safeguard
title: 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software
description: CIS Controls v8 safeguard 4.8 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '4.8'
  cis_control: '4'
  implementation_group: IG2
  iso27001:
  - A.8.9
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 1e3e44a2ed50956975d09fdde857e6675eacc482d522b7ff86e3cd8653a90a0e
---

# Description

Uninstall or disable unnecessary services on enterprise assets and software, such as an unused file sharing service, web application module, or service function.[^cis-mapping]

# Classification

- CIS Control 4: Secure Configuration of Enterprise Assets and Software
- Implementation Group: IG2
- Asset type: Devices
- Security function: Protect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.8.9](../iso27001/a-8.9.md) | Configuration management | Subset | official |

# Checks mapped to this safeguard

- [1.5.3 Ensure Automatic Error Reporting is not enabled.](../checks/cis-ubuntu24-1.5.3.md)
- [1.8.1 Ensure GNOME Display Manager is removed.](../checks/cis-ubuntu24-1.8.1.md)
- [1.8.10 Ensure XDCMP is not enabled.](../checks/cis-ubuntu24-1.8.10.md)
- [2.2.1 Ensure X Window System is not installed.](../checks/cis-ubuntu24-2.2.1.md)
- [2.2.2 Ensure Avahi Server is not installed.](../checks/cis-ubuntu24-2.2.2.md)
- [2.2.3 Ensure CUPS is not installed.](../checks/cis-ubuntu24-2.2.3.md)
- [2.2.4 Ensure DHCP Server is not installed.](../checks/cis-ubuntu24-2.2.4.md)
- [2.2.5 Ensure LDAP server is not installed.](../checks/cis-ubuntu24-2.2.5.md)
- [2.2.6 Ensure NFS is not installed.](../checks/cis-ubuntu24-2.2.6.md)
- [2.2.7 Ensure DNS Server is not installed.](../checks/cis-ubuntu24-2.2.7.md)
- [2.2.8 Ensure FTP Server is not installed.](../checks/cis-ubuntu24-2.2.8.md)
- [2.2.9 Ensure HTTP server is not installed.](../checks/cis-ubuntu24-2.2.9.md)
- [2.2.10 Ensure IMAP and POP3 server are not installed.](../checks/cis-ubuntu24-2.2.10.md)
- [2.2.11 Ensure Samba is not installed.](../checks/cis-ubuntu24-2.2.11.md)
- [2.2.12 Ensure HTTP Proxy Server is not installed.](../checks/cis-ubuntu24-2.2.12.md)
- [2.2.13 Ensure SNMP Server is not installed.](../checks/cis-ubuntu24-2.2.13.md)
- [2.2.14 Ensure NIS Server is not installed.](../checks/cis-ubuntu24-2.2.14.md)
- [2.2.15 Ensure mail transfer agent is configured for local-only mode.](../checks/cis-ubuntu24-2.2.15.md)
- [2.2.16 Ensure rsync service is either not installed or masked.](../checks/cis-ubuntu24-2.2.16.md)
- [2.3.1 Ensure NIS Client is not installed.](../checks/cis-ubuntu24-2.3.1.md)
- [2.3.2 Ensure rsh client is not installed.](../checks/cis-ubuntu24-2.3.2.md)
- [2.3.3 Ensure talk client is not installed.](../checks/cis-ubuntu24-2.3.3.md)
- [2.3.4 Ensure telnet client is not installed.](../checks/cis-ubuntu24-2.3.4.md)
- [2.3.5 Ensure LDAP client is not installed.](../checks/cis-ubuntu24-2.3.5.md)
- [2.3.6 Ensure RPC is not installed.](../checks/cis-ubuntu24-2.3.6.md)
- [4.2.1.1.4 Ensure journald is not configured to recieve logs from a remote client.](../checks/cis-ubuntu24-4.2.1.1.4.md)
- [4.2.2.7 Ensure rsyslog is not configured to receive logs from a remote client.](../checks/cis-ubuntu24-4.2.2.7.md)
- [5.2.12 Ensure SSH X11 forwarding is disabled.](../checks/cis-ubuntu24-5.2.12.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 4.8.
