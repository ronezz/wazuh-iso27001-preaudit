---
type: Check
title: 5.2.6 Ensure SSH PAM is enabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38637.
ids:
  cis: 5.2.6
  wazuh_check: 38637
  cis_csc_v8:
  - '4.1'
  cis_csc_v7:
  - '5.1'
  mitre_techniques:
  - T1021
  - T1021.004
  mitre_tactics:
  - TA0001
  mitre_mitigations:
  - M1035
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 912a049a862b1a10b7a7823f644874446dc282a2a399f5768eb90a0a583039bf
---

# Description

The UsePAM directive enables the Pluggable Authentication Module (PAM) interface. If set to yes this will enable PAM authentication using ChallengeResponseAuthentication and PasswordAuthentication directives in addition to PAM account and session module processing for all authentication types.[^cis-policy]

# Rationale

When usePAM is set to yes, PAM runs through account and session types properly. This is important if you want to restrict access to services based off of IP, time or other factors of the account. Additionally, you can make sure users inherit certain environment variables on login or disallow access to the server.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: UsePAM yes
```

# Mappings

- CIS Controls v8: [4.1](../safeguards/csc-v8-4.1.md)
- MITRE ATT&CK techniques: T1021, T1021.004
- MITRE ATT&CK mitigations: M1035

# References

- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38637.
