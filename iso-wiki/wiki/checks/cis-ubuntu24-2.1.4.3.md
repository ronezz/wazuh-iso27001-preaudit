---
type: Check
title: 2.1.4.3 Ensure ntp is running as user ntp.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38549.
ids:
  cis: 2.1.4.3
  wazuh_check: 38549
  cis_csc_v8:
  - '8.4'
  cis_csc_v7:
  - '6.1'
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: c09c2eb33b9d93fb4d8a031f65f913ffd9bdf3e559e1a65e8209c98d9817233d
---

# Description

The ntp package is installed with a dedicated user account ntp. This account is granted the access required by the ntpd daemon Note: If chrony or systemd-timesyncd are used, ntp should be removed and this section skipped This recommendation only applies if ntp is in use on the system Only one time synchronization method should be in use on the system.[^cis-policy]

# Rationale

The ntpd daemon should run with only the required privilege.[^cis-policy]

# Remediation

```text
Add or edit the following line in /etc/init.d/ntp: RUNASUSER=ntp Run the following command to restart ntp.servocee: # systemctl restart ntp.service OR If another time synchronization service is in use on the system, run the following command to remove ntp from the system: # apt purge ntp Default Value: user ntp.
```

# Mappings

- CIS Controls v8: [8.4](../safeguards/csc-v8-8.4.md)

# References

- http://www.ntp.org/

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38549.
