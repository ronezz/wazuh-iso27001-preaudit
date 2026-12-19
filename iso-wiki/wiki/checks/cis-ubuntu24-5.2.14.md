---
type: Check
title: 5.2.14 Ensure only strong MAC algorithms are used.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38645.
ids:
  cis: 5.2.14
  wazuh_check: 38645
  cis_csc_v8:
  - '3.10'
  cis_csc_v7:
  - '14.4'
  - '16.5'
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
content_sha256: b3e1c33281d7e0133cac9ad42863428b3b6fea71d20658591eb0b8286ea84a09
---

# Description

This variable limits the types of MAC algorithms that SSH can use during communication. Note: - Some organizations may have stricter requirements for approved MACs. - Ensure that MACs used are in compliance with site policy. - The only "strong" MACs currently FIPS 140-2 approved are: > hmac-sha2-256 > hmac-sha2-512 - The Supported MACs are: hmac-md5 hmac-md5-96 hmac-sha1 hmac-sha1-96 hmac-sha2-256 hmac-sha2-512 umac-64@openssh.com umac-128@openssh.com hmac-md5-etm@openssh.com hmac-md5-96-etm@openssh.com hmac-sha1-etm@openssh.com hmac-sha1-96-etm@openssh.com hmac-sha2-256-etm@openssh.com hmac-sha2-512-etm@openssh.com umac-64-etm@openssh.com umac-128-etm@openssh.com.[^cis-policy]

# Rationale

MD5 and 96-bit MAC algorithms are considered weak and have been shown to increase exploitability in SSH downgrade attacks. Weak algorithms continue to have a great deal of attention as a weak spot that can be exploited with expanded computing power. An attacker that breaks the algorithm could take advantage of a MiTM position to decrypt the SSH tunnel and capture credentials and information.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file and add/modify the MACs line to contain a comma separated list of the site approved MACs. Example: MACs hmac-sha2-512-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512,hmac-sha2-256
```

# Mappings

- CIS Controls v8: [3.10](../safeguards/csc-v8-3.10.md)
- MITRE ATT&CK techniques: T1040, T1557
- MITRE ATT&CK mitigations: M1041

# References

- http://www.mitls.org/pages/attacks/SLOTH
- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38645.
