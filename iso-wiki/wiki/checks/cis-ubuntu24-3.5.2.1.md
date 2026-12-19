---
type: Check
title: 3.5.2.1 Ensure nftables is installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38578.
ids:
  cis: 3.5.2.1
  wazuh_check: 38578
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
content_sha256: 8b2709439e25097f6ace6e63dec33ba81584575894813813b6b1345c89bc63c8
---

# Description

nftables provides a new in-kernel packet classification framework that is based on a network-specific Virtual Machine (VM) and a new nft userspace command line tool. nftables reuses the existing Netfilter subsystems such as the existing hook infrastructure, the connection tracking system, NAT, userspace queuing and logging subsystem. Notes: nftables is available in Linux kernel 3.13 and newer Only one firewall utility should be installed and configured Changing firewall settings while connected over the network can result in being locked out of the system.[^cis-policy]

# Rationale

nftables is a subsystem of the Linux kernel that can protect against threats originating from within a corporate network to include malicious mobile code and poorly configured software on a host.[^cis-policy]

# Remediation

```text
Run the following command to install nftables: # apt install nftables
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004
- MITRE ATT&CK mitigations: M1031, M1037

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38578.
