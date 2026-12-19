---
type: Check
title: 5.2.12 Ensure SSH X11 forwarding is disabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38643.
ids:
  cis: 5.2.12
  wazuh_check: 38643
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1210
  mitre_tactics:
  - TA0008
  mitre_mitigations:
  - M1042
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 2940834e8cf12ff17999e5378f6ae390f6b04695ced05128edfb5162642377b7
---

# Description

The X11Forwarding parameter provides the ability to tunnel X11 traffic through the connection to enable remote graphic connections.[^cis-policy]

# Rationale

Disable X11 forwarding unless there is an operational requirement to use X11 applications directly. There is a small risk that the remote X11 servers of users who are logged in via SSH with X11 forwarding could be compromised by other users on the X11 server. Note that even if X11 forwarding is disabled, users can always install their own forwarders.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: X11Forwarding no
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1210
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38643.
