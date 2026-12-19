---
type: Check
title: 5.2.8 Ensure SSH HostbasedAuthentication is disabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38639.
ids:
  cis: 5.2.8
  wazuh_check: 38639
  cis_csc_v8:
  - '4.1'
  cis_csc_v7:
  - '16.3'
  mitre_techniques:
  - T1078
  - T1078.001
  - T1078.003
  mitre_tactics:
  - TA0001
  mitre_mitigations:
  - M1042
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: eacbf14beeb22cf57abe7031761cb16ae51d02d5ba3fe909183d2b7adc88370f
---

# Description

The HostbasedAuthentication parameter specifies if authentication is allowed through trusted hosts via the user of .rhosts, or /etc/hosts.equiv, along with successful public key client host authentication.[^cis-policy]

# Rationale

Even though the .rhosts files are ineffective if support is disabled in /etc/pam.conf, disabling the ability to use .rhosts files in SSH provides an additional layer of protection.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: HostbasedAuthentication no
```

# Mappings

- CIS Controls v8: [4.1](../safeguards/csc-v8-4.1.md)
- MITRE ATT&CK techniques: T1078, T1078.001, T1078.003
- MITRE ATT&CK mitigations: M1042

# References

- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38639.
