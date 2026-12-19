---
type: Check
title: 3.5.1.2 Ensure iptables-persistent is not installed with ufw.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38574.
ids:
  cis: 3.5.1.2
  wazuh_check: 38574
  cis_csc_v8:
  - '4.4'
  - '4.5'
  cis_csc_v7:
  - '9.4'
  mitre_techniques:
  - T1562
  - T1562.004
  mitre_tactics:
  - TA0005
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: c43b38af76d2b5b50565ee25ee11bb4d365321a46fda1289a3814d5d86641795
---

# Description

The iptables-persistent is a boot-time loader for netfilter rules, iptables plugin.[^cis-policy]

# Rationale

Running both ufw and the services included in the iptables-persistent package may lead to conflict.[^cis-policy]

# Remediation

```text
Run the following command to remove the iptables-persistent package: # apt purge iptables-persistent
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38574.
