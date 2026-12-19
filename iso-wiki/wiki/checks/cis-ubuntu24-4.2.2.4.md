---
type: Check
title: 4.2.2.4 Ensure rsyslog default file permissions are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38623.
ids:
  cis: 4.2.2.4
  wazuh_check: 38623
  cis_csc_v8:
  - '3.3'
  - '8.2'
  cis_csc_v7:
  - '5.1'
  - '6.2'
  - '6.3'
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
content_sha256: 1697f7bbf7c2bea881b459af8338b97217fa772d65f3c544f306da63299c2cec
---

# Description

RSyslog will create logfiles that do not already exist on the system. This setting controls what permissions will be applied to these newly created files.[^cis-policy]

# Rationale

It is important to ensure that log files have the correct permissions to ensure that sensitive data is archived and protected.[^cis-policy]

# Impact

The systems global umask could override, but only making the file permissions stricter, what is configured in RSyslog with the FileCreateMode directive. RSyslog also has it's own $umask directive that can alter the intended file creation mode. In addition, consideration should be given to how FileCreateMode is used. Thus it is critical to ensure that the intended file creation mode is not overridden with less restrictive settings in /etc/rsyslog.conf, /etc/rsyslog.d/*conf files and that FileCreateMode is set before any file is created.[^cis-policy]

# Remediation

```text
Edit either /etc/rsyslog.conf or a dedicated .conf file in /etc/rsyslog.d/ and set $FileCreateMode to 0640 or more restrictive: $FileCreateMode 0640 Restart the service: # systemctl restart rsyslog
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md), [8.2](../safeguards/csc-v8-8.2.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1083

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38623.
