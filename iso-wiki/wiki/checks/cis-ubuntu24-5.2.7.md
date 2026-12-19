---
type: Check
title: 5.2.7 Ensure SSH root login is disabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38638.
ids:
  cis: 5.2.7
  wazuh_check: 38638
  cis_csc_v8:
  - '5.4'
  cis_csc_v7:
  - '4.3'
  mitre_techniques:
  - T1021
  mitre_tactics:
  - TA0008
  mitre_mitigations:
  - M1042
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: c3e7a166ec7d4d3fe356863c99c12751a4404fa02e2495aabe0862af60983b54
---

# Description

The PermitRootLogin parameter specifies if the root user can log in using SSH. The default is prohibit-password.[^cis-policy]

# Rationale

Disallowing root logins over SSH requires system admins to authenticate using their own individual account, then escalating to root. This limits opportunity for non-repudiation and provides a clear audit trail in the event of a security incident.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: PermitRootLogin no
```

# Mappings

- CIS Controls v8: [5.4](../safeguards/csc-v8-5.4.md)
- MITRE ATT&CK techniques: T1021
- MITRE ATT&CK mitigations: M1042

# References

- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38638.
