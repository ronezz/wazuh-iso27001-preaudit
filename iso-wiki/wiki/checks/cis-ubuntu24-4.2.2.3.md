---
type: Check
title: 4.2.2.3 Ensure journald is configured to send logs to rsyslog.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38622.
ids:
  cis: 4.2.2.3
  wazuh_check: 38622
  cis_csc_v8:
  - '8.2'
  - '8.9'
  cis_csc_v7:
  - '6.2'
  - '6.3'
  - '6.5'
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 65c2147c9e0a053a7178117e3de782e9237d3e3b67bbaf4619523adb6ff6ecb5
---

# Description

Data from journald may be stored in volatile memory or persisted locally on the server. Utilities exist to accept remote export of journald logs, however, use of the RSyslog service provides a consistent means of log collection and export.[^cis-policy]

# Rationale

IF RSyslog is the preferred method for capturing logs, all logs of the system should be sent to it for further processing.[^cis-policy]

# Remediation

```text
Edit the /etc/systemd/journald.conf file and add the following line: ForwardToSyslog=yes Restart the service: # systemctl restart rsyslog.
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md), [8.9](../safeguards/csc-v8-8.9.md)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38622.
