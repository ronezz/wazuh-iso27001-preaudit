---
type: Check
title: 5.2.15 Ensure only strong Key Exchange algorithms are used.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38646.
ids:
  cis: 5.2.15
  wazuh_check: 38646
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
content_sha256: 6f217f119b2545b9f9a2ea3ef386454f0b343a202c8d1b0165733f81ad64b558
---

# Description

Key exchange is any method in cryptography by which cryptographic keys are exchanged between two parties, allowing use of a cryptographic algorithm. If the sender and receiver wish to exchange encrypted messages, each must be equipped to encrypt messages to be sent and decrypt messages received. Notes: - Kex algorithms have a higher preference the earlier they appear in the list - Some organizations may have stricter requirements for approved Key exchange algorithms - Ensure that Key exchange algorithms used are in compliance with site policy - The only Key Exchange Algorithms currently FIPS 140-2 approved are: > ecdh-sha2-nistp256 > ecdh-sha2-nistp384 > ecdh-sha2-nistp521 > diffie-hellman-group-exchange-sha256 > diffie-hellman-group16-sha512 > diffie-hellman-group18-sha512 > diffie-hellman-group14-sha256 - The Key Exchange algorithms supported by OpenSSH 8.2 are: curve25519-sha256 curve25519-sha256@libssh.org diffie-hellman-group1-sha1 diffie-hellman-group14-sha1 diffie-hellman-group14-sha256 diffie-hellman-group16-sha512 diffie-hellman-group18-sha512 diffie-hellman-group-exchange-sha1 diffie-hellman-group-exchange-sha256 ecdh-sha2-nistp256 ecdh-sha2-nistp384 ecdh-sha2-nistp521 sntrup4591761x25519-sha512@tinyssh.org.[^cis-policy]

# Rationale

Key exchange methods that are considered weak should be removed. A key exchange method may be weak because too few bits are used, or the hashing algorithm is considered too weak. Using weak algorithms could expose connections to man-in-the-middle attacks.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file add/modify the KexAlgorithms line to contain a comma separated list of the site approved key exchange algorithms Example: KexAlgorithms curve25519-sha256,curve25519-sha256@libssh.org,diffie-hellman-group14-sha256,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,ecdh-sha2-nistp521,ecdh-sha2-nistp384,ecdh-sha2-nistp256,diffie-hellman-group-exchange-sha256
```

# Mappings

- CIS Controls v8: [3.10](../safeguards/csc-v8-3.10.md)
- MITRE ATT&CK techniques: T1040, T1557
- MITRE ATT&CK mitigations: M1041

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38646.
