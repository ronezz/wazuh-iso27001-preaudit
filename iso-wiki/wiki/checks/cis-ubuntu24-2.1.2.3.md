---
type: Check
title: 2.1.2.3 Ensure chrony is enabled and running.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38546.
ids:
  cis: 2.1.2.3
  wazuh_check: 38546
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
content_sha256: 27eab55b65a6960b5f7048d485f30dde7667c768765babff8c4133d780d7724a
---

# Description

chrony is a daemon for synchronizing the system clock across the network.[^cis-policy]

# Rationale

chrony needs to be enabled and running in order to synchronize the system to a timeserver. Time synchronization is important to support time sensitive security mechanisms and to ensure log files have consistent time records across the enterprise to aid in forensic investigations.[^cis-policy]

# Remediation

```text
IF chrony is in use on the system, run the following commands: Run the following command to unmask chrony.service: # systemctl unmask chrony.service Run the following command to enable and start chrony.service: # systemctl --now enable chrony.service OR If another time synchronization service is in use on the system, run the following command to remove chrony: # apt purge chrony.
```

# Mappings

- CIS Controls v8: [8.4](../safeguards/csc-v8-8.4.md)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38546.
