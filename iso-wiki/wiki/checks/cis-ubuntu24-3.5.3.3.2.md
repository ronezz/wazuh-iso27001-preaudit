---
type: Check
title: 3.5.3.3.2 Ensure ip6tables loopback traffic is configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38589.
ids:
  cis: 3.5.3.3.2
  wazuh_check: 38589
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
content_sha256: 9ca1d232ba82c47dfa5b24766f7a3807fa2090d7407830ba581e0cc4f47c4bab
---

# Description

Configure the loopback interface to accept traffic. Configure all other interfaces to deny traffic to the loopback network (::1). Note: Changing firewall settings while connected over network can result in being locked out of the system Remediation will only affect the active system firewall, be sure to configure the default policy in your firewall management to apply on boot as well.[^cis-policy]

# Rationale

Loopback traffic is generated between processes on machine and is typically critical to operation of the system. The loopback interface is the only place that loopback network (::1) traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.[^cis-policy]

# Remediation

```text
Run the following commands to implement the loopback rules: # ip6tables -A INPUT -i lo -j ACCEPT # ip6tables -A OUTPUT -o lo -j ACCEPT # ip6tables -A INPUT -s ::1 -j DROP
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004
- MITRE ATT&CK mitigations: M1031, M1037

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38589.
