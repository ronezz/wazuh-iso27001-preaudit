---
type: Check
title: 5.3.5 Ensure re-authentication for privilege escalation is not disabled globally.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38658.
ids:
  cis: 5.3.5
  wazuh_check: 38658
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
content_sha256: 8413a821feae9ec46932df4fe149311c0aa3302dccecbf87d98382205b2f6add
---

# Description

The operating system must be configured so that users must re-authenticate for privilege escalation.[^cis-policy]

# Rationale

Without re-authentication, users may access resources or perform tasks for which they do not have authorization. When operating systems provide the capability to escalate a functional capability, it is critical the user re-authenticate.[^cis-policy]

# Remediation

```text
Configure the operating system to require users to reauthenticate for privilege escalation. Based on the outcome of the audit procedure, use visudo -f <PATH TO FILE> to edit the relevant sudoers file. Remove any occurrences of !authenticate tags in the file(s).
```

# Mappings

- CIS Controls v8: [5.4](../safeguards/csc-v8-5.4.md)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38658.
