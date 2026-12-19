---
type: Check
title: 3.5.3.1.3 Ensure ufw is uninstalled or disabled with iptables.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38585.
ids:
  cis: 3.5.3.1.3
  wazuh_check: 38585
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
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: acd1457fde332c32955b67b61455ece4a43662f0a62b8509152102c4ad9231a5
---

# Description

Uncomplicated Firewall (UFW) is a program for managing a netfilter firewall designed to be easy to use. Uses a command-line interface consisting of a small number of simple commands Uses iptables for configuration.[^cis-policy]

# Rationale

Running iptables.persistent with ufw enabled may lead to conflict and unexpected results.[^cis-policy]

# Remediation

```text
Run one of the following commands to either remove ufw or stop and mask ufw Run the following command to remove ufw: # apt purge ufw OR Run the following commands to disable ufw: # ufw disable # systemctl stop ufw # systemctl mask ufw.
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38585.
