---
type: Check
title: 3.5.1.1 Ensure ufw is installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38573.
ids:
  cis: 3.5.1.1
  wazuh_check: 38573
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
content_sha256: 28e59cca34b0abf97f046459087eddbde9092572c96e4035b210023612297bfd
---

# Description

The Uncomplicated Firewall (ufw) is a frontend for iptables and is particularly well-suited for host-based firewalls. ufw provides a framework for managing netfilter, as well as a command-line interface for manipulating the firewall.[^cis-policy]

# Rationale

A firewall utility is required to configure the Linux kernel's netfilter framework via the iptables or nftables back-end. The Linux kernel's netfilter framework host-based firewall can protect against threats originating from within a corporate network to include malicious mobile code and poorly configured software on a host. Note: Only one firewall utility should be installed and configured. UFW is dependent on the iptables package.[^cis-policy]

# Remediation

```text
Run the following command to install Uncomplicated Firewall (UFW): apt install ufw
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004
- MITRE ATT&CK mitigations: M1031, M1037

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38573.
