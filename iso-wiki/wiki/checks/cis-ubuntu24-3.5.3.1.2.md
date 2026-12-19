---
type: Check
title: 3.5.3.1.2 Ensure nftables is not installed with iptables.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38584.
ids:
  cis: 3.5.3.1.2
  wazuh_check: 38584
  cis_csc_v8:
  - '4.4'
  - '4.5'
  cis_csc_v7:
  - '9.4'
  mitre_techniques:
  - T1562
  - T1562.004
  mitre_tactics:
  - TA0011
  mitre_mitigations:
  - M1031
  - M1037
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: a38a83ceeb66f3301a48c1cb5fb9865b744cfaf03a096ea5ccb35430c0400007
---

# Description

nftables is a subsystem of the Linux kernel providing filtering and classification of network packets/datagrams/frames and is the successor to iptables.[^cis-policy]

# Rationale

Running both iptables and nftables may lead to conflict.[^cis-policy]

# Remediation

```text
Run the following command to remove nftables: # apt purge nftables
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004
- MITRE ATT&CK mitigations: M1031, M1037

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38584.
