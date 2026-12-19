---
type: Check
title: 3.5.2.8 Ensure nftables default deny firewall policy.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38581.
ids:
  cis: 3.5.2.8
  wazuh_check: 38581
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
content_sha256: 97bec47f3392d8917fa7855ab8c2701877dc599e054b85bc8eb1b67ce75b4c0d
---

# Description

Base chain policy is the default verdict that will be applied to packets reaching the end of the chain.[^cis-policy]

# Rationale

There are two policies: accept (Default) and drop. If the policy is set to accept, the firewall will accept any packet that is not configured to be denied and the packet will continue transversing the network stack. It is easier to white list acceptable usage than to black list unacceptable usage. Note: Changing firewall settings while connected over network can result in being locked out of the system.[^cis-policy]

# Impact

If configuring nftables over ssh, creating a base chain with a policy of drop will cause loss of connectivity. Ensure that a rule allowing ssh has been added to the base chain prior to setting the base chain's policy to drop.[^cis-policy]

# Remediation

```text
Run the following command for the base chains with the input, forward, and output hooks to implement a default DROP policy: # nft chain <table family> <table name> <chain name> { policy drop \; } Example: # nft chain inet filter input { policy drop \; } # nft chain inet filter forward { policy drop \; } # nft chain inet filter output { policy drop \; } Default Value: accept
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004
- MITRE ATT&CK mitigations: M1031, M1037

# References

- Manual Page nft

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38581.
