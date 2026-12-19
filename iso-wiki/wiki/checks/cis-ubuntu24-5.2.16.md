---
type: Check
title: 5.2.16 Ensure SSH AllowTcpForwarding is disabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38647.
ids:
  cis: 5.2.16
  wazuh_check: 38647
  cis_csc_v8:
  - '4.1'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1048
  - T1048.002
  - T1572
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
content_sha256: 3edb58f04223512a4618f55ac9ae6fcf854953aacafeabbfea7035fb339762b9
---

# Description

SSH port forwarding is a mechanism in SSH for tunneling application ports from the client to the server, or servers to clients. It can be used for adding encryption to legacy applications, going through firewalls, and some system administrators and IT professionals use it for opening backdoors into the internal network from their home machines.[^cis-policy]

# Rationale

Leaving port forwarding enabled can expose the organization to security risks and backdoors. SSH connections are protected with strong encryption. This makes their contents invisible to most deployed network monitoring and traffic filtering solutions. This invisibility carries considerable risk potential if it is used for malicious purposes such as data exfiltration. Cybercriminals or malware could exploit SSH to hide their unauthorized communications, or to exfiltrate stolen data from the target network.[^cis-policy]

# Impact

SSH tunnels are widely used in many corporate environments. In some environments the applications themselves may have very limited native support for security. By utilizing tunneling, compliance with SOX, HIPAA, PCI-DSS, and other standards can be achieved without having to modify the applications.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: AllowTcpForwarding no
```

# Mappings

- CIS Controls v8: [4.1](../safeguards/csc-v8-4.1.md)
- MITRE ATT&CK techniques: T1048, T1048.002, T1572
- MITRE ATT&CK mitigations: M1042

# References

- https://www.ssh.com/ssh/tunneling/example

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38647.
