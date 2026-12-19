---
type: Check
title: 3.5.2.4 Ensure a nftables table exists.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38579.
ids:
  cis: 3.5.2.4
  wazuh_check: 38579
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
content_sha256: 2626ce5bc0bb54099e78aa7e2607fa61b0e898e993439659aedbec3f39ee8d01
---

# Description

Tables hold chains. Each table only has one address family and only applies to packets of this family. Tables can have one of five families.[^cis-policy]

# Rationale

nftables doesn't have any default tables. Without a table being build, nftables will not filter network traffic.[^cis-policy]

# Impact

Adding rules to a running nftables can cause loss of connectivity to the system.[^cis-policy]

# Remediation

```text
Run the following command to create a table in nftables # nft create table inet <table name> Example: # nft create table inet filter
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004
- MITRE ATT&CK mitigations: M1031, M1037

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38579.
