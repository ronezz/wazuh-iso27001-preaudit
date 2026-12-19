---
type: Check
title: 3.5.2.5 Ensure nftables base chains exist.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38580.
ids:
  cis: 3.5.2.5
  wazuh_check: 38580
  cis_csc_v8:
  - '4.4'
  - '4.5'
  cis_csc_v7:
  - '9.4'
  mitre_techniques:
  - T1562
  - T1562.004
  mitre_tactics:
  - TA0005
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
content_sha256: fa19b7fc3daa0c82651a56f031196629a11413bdd297073e9893419d2b05aa84
---

# Description

Chains are containers for rules. They exist in two kinds, base chains and regular chains. A base chain is an entry point for packets from the networking stack, a regular chain may be used as jump target and is used for better rule organization.[^cis-policy]

# Rationale

If a base chain doesn't exist with a hook for input, forward, and delete, packets that would flow through those chains will not be touched by nftables.[^cis-policy]

# Impact

If configuring nftables over ssh, creating a base chain with a policy of drop will cause loss of connectivity. Ensure that a rule allowing ssh has been added to the base chain prior to setting the base chain's policy to drop.[^cis-policy]

# Remediation

```text
Run the following command to create the base chains: # nft create chain inet <table name> <base chain name> { type filter hook <(input|forward|output)> priority 0 \; } Example: # nft create chain inet filter input { type filter hook input priority 0 \; } # nft create chain inet filter forward { type filter hook forward priority 0 \; } # nft create chain inet filter output { type filter hook output priority 0 \; }
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004
- MITRE ATT&CK mitigations: M1031, M1037

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38580.
