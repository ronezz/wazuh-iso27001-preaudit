---
type: Check
title: 5.3.6 Ensure sudo authentication timeout is configured correctly.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38659.
ids:
  cis: 5.3.6
  wazuh_check: 38659
  cis_csc_v8:
  - '5.4'
  cis_csc_v7:
  - '4.3'
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 313215070a108f0de599d4587d659f0550cfef3c2da522b3a27fc043f23ea3c5
---

# Description

sudo caches used credentials for a default of 15 minutes. This is for ease of use when there are multiple administrative tasks to perform. The timeout can be modified to suit local security policies. This default is distribution specific. See audit section for further information.[^cis-policy]

# Rationale

Setting a timeout value reduces the window of opportunity for unauthorized privileged access to another user.[^cis-policy]

# Remediation

```text
If the currently configured timeout is larger than 15 minutes, edit the file listed in the audit section with visudo -f <PATH TO FILE> and modify the entry timestamp_timeout= to 15 minutes or less as per your site policy. The value is in minutes. This particular entry may appear on its own, or on the same line as env_reset. See the following two examples:  Defaults env_reset, timestamp_timeout=15 Defaults timestamp_timeout=15 Defaults env_reset
```

# Mappings

- CIS Controls v8: [5.4](../safeguards/csc-v8-5.4.md)

# References

- https://www.sudo.ws/man/1.9.0/sudoers.man.html

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38659.
