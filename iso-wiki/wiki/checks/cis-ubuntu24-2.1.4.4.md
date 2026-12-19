---
type: Check
title: 2.1.4.4 Ensure ntp is enabled and running.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38550.
ids:
  cis: 2.1.4.4
  wazuh_check: 38550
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
content_sha256: ccd2d7f0cc19775ae7565a6516cc3e479f765bcf638f35882466f5d4f3c57ccd
---

# Description

ntp is a daemon for synchronizing the system clock across the network.[^cis-policy]

# Rationale

ntp needs to be enabled and running in order to synchronize the system to a timeserver. Time synchronization is important to support time sensitive security mechanisms and to ensure log files have consistent time records across the enterprise to aid in forensic investigations.[^cis-policy]

# Remediation

```text
IF ntp is in use on the system, run the following commands: Run the following command to unmask ntp.service: # systemctl unmask ntp.service Run the following command to enable and start ntp.service: # systemctl --now enable ntp.service OR If another time synchronization service is in use on the system, run the following command to remove ntp: # apt purge ntp.
```

# Mappings

- CIS Controls v8: [8.4](../safeguards/csc-v8-8.4.md)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38550.
