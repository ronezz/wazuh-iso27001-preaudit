---
type: Check
title: 2.1.3.2 Ensure systemd-timesyncd is enabled and running.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38547.
ids:
  cis: 2.1.3.2
  wazuh_check: 38547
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
content_sha256: 17968f5024c78df829525325f482bb23ebf2655c928b9bd558a66623b43abb6d
---

# Description

systemd-timesyncd is a daemon that has been added for synchronizing the system clock across the network.[^cis-policy]

# Rationale

systemd-timesyncd needs to be enabled and running in order to synchronize the system to a timeserver. Time synchronization is important to support time sensitive security mechanisms and to ensure log files have consistent time records across the enterprise to aid in forensic investigations.[^cis-policy]

# Remediation

```text
IF systemd-timesyncd is in use on the system, run the following commands: Run the following command to unmask systemd-timesyncd.service: # systemctl unmask systemd-timesyncd.service Run the following command to enable and start systemd-timesyncd.service: # systemctl --now enable systemd-timesyncd.service OR If another time synchronization service is in use on the system, run the following command to stop and mask systemd-timesyncd: # systemctl --now mask systemd-timesyncd.service
```

# Mappings

- CIS Controls v8: [8.4](../safeguards/csc-v8-8.4.md)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38547.
