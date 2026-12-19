---
type: Check
title: 5.2.13 Ensure only strong Ciphers are used.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38644.
ids:
  cis: 5.2.13
  wazuh_check: 38644
  cis_csc_v8:
  - '3.10'
  cis_csc_v7:
  - '14.4'
  mitre_techniques:
  - T1040
  - T1557
  mitre_tactics:
  - TA0006
  mitre_mitigations:
  - M1041
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 1a53b9d5cff8cccd38cf11103779cc95b91f351794197a6d10e53b6b8e0d565b
---

# Description

This variable limits the ciphers that SSH can use during communication. Note: - Some organizations may have stricter requirements for approved ciphers. - Ensure that ciphers used are in compliance with site policy. - The only "strong" ciphers currently FIPS 140-2 compliant are: > aes256-ctr > aes192-ctr > aes128-ctr - Supported ciphers in openSSH 8.2: 3des-cbc aes128-cbc aes192-cbc aes256-cbc aes128-ctr aes192-ctr aes256-ctr aes128-gcm@openssh.com aes256-gcm@openssh.com chacha20-poly1305@openssh.com.[^cis-policy]

# Rationale

Weak ciphers that are used for authentication to the cryptographic module cannot be relied upon to provide confidentiality or integrity, and system data may be compromised. - The Triple DES ciphers, as used in SSH, have a birthday bound of approximately four billion blocks, which makes it easier for remote attackers to obtain clear text data via a birthday attack against a long-duration encrypted session, aka a "Sweet32" attack. - Error handling in the SSH protocol; Client and Server, when using a block cipher algorithm in Cipher Block Chaining (CBC) mode, makes it easier for remote attackers to recover certain plain text data from an arbitrary block of cipher text in an SSH session via unknown vectors.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file add/modify the Ciphers line to contain a comma separated list of the site approved ciphers. Example: Ciphers chacha20-poly1305@openssh.com,aes256-gcm@openssh.com,aes128- gcm@openssh.com,aes256-ctr,aes192-ctr,aes128-ctr
```

# Mappings

- CIS Controls v8: [3.10](../safeguards/csc-v8-3.10.md)
- MITRE ATT&CK techniques: T1040, T1557
- MITRE ATT&CK mitigations: M1041

# References

- https://nvd.nist.gov/vuln/detail/CVE-2016-2183
- https://www.openssh.com/txt/cbc.adv
- https://nvd.nist.gov/vuln/detail/CVE-2008-5161
- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38644.
