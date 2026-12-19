---
type: Check
title: 5.3.4 Ensure users must provide password for privilege escalation.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38657.
ids:
  cis: 5.3.4
  wazuh_check: 38657
  cis_csc_v8:
  - '5.4'
  cis_csc_v7:
  - '4.3'
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 917e3926e6d081e28a3b776223df1a2fce076444331875cd19a396cd88e40a6f
---

# Description

The operating system must be configured so that users must provide a password for privilege escalation.[^cis-policy]

# Rationale

Without (re-)authentication, users may access resources or perform tasks for which they do not have authorization. When operating systems provide the capability to escalate a functional capability, it is critical the user (re-)authenticate.[^cis-policy]

# Impact

This will prevent automated processes from being able to elevate privileges.[^cis-policy]

# Remediation

```text
Based on the outcome of the audit procedure, use visudo -f <PATH TO FILE> to edit the relevant sudoers file. Remove any line with occurrences of NOPASSWD tags in the file.
```

# Mappings

- CIS Controls v8: [5.4](../safeguards/csc-v8-5.4.md)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38657.
