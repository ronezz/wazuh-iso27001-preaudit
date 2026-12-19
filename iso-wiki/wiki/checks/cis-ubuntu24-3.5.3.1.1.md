---
type: Check
title: 3.5.3.1.1 Ensure iptables packages are installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38583.
ids:
  cis: 3.5.3.1.1
  wazuh_check: 38583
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
content_sha256: f5c969387cdf77d2d7e0be6397604333bbf0a857c9a955175212f53a244bf6d3
---

# Description

iptables is a utility program that allows a system administrator to configure the tables provided by the Linux kernel firewall, implemented as different Netfilter modules, and the chains and rules it stores. Different kernel modules and programs are used for different protocols; iptables applies to IPv4, ip6tables to IPv6, arptables to ARP, and ebtables to Ethernet frames.[^cis-policy]

# Rationale

A method of configuring and maintaining firewall rules is necessary to configure a Host Based Firewall.[^cis-policy]

# Remediation

```text
Run the following command to install iptables and iptables-persistent # apt install iptables iptables-persistent
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004
- MITRE ATT&CK mitigations: M1031, M1037

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38583.
