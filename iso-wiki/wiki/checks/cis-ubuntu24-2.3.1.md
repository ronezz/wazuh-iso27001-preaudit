---
type: Check
title: 2.3.1 Ensure NIS Client is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38567.
ids:
  cis: 2.3.1
  wazuh_check: 38567
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '2.6'
  mitre_techniques:
  - T1203
  - T1543
  - T1543.002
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
content_sha256: 937105b9b2e5544fb79a8871c5a125d1f1ab6423e19dd1f91ff9be3fed40f16a
---

# Description

The Network Information Service (NIS), formerly known as Yellow Pages, is a clientserver directory service protocol used to distribute system configuration files. The NIS client was used to bind a machine to an NIS server and receive the distributed configuration files.[^cis-policy]

# Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed.[^cis-policy]

# Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.[^cis-policy]

# Remediation

```text
Uninstall nis: # apt purge nis
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38567.
