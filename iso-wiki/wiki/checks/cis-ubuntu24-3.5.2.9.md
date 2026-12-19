---
type: Check
title: 3.5.2.9 Ensure nftables service is enabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38582.
ids:
  cis: 3.5.2.9
  wazuh_check: 38582
  cis_csc_v8:
  - '4.4'
  - '4.5'
  cis_csc_v7:
  - '9.4'
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: a9f9c7d83aa458806dea3bfccab9958e0b8fb371b0dd029e60f1054cd2fa4227
---

# Description

The nftables service allows for the loading of nftables rulesets during boot, or starting on the nftables service.[^cis-policy]

# Rationale

The nftables service restores the nftables rules from the rules files referenced in the /etc/nftables.conf file during boot or the starting of the nftables service.[^cis-policy]

# Remediation

```text
Run the following command to enable the nftables service: # systemctl enable nftables.
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38582.
