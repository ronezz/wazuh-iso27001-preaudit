---
type: Check
title: 1.5.3 Ensure Automatic Error Reporting is not enabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38531.
ids:
  cis: 1.5.3
  wazuh_check: 38531
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 071381b4a250073c77de8f7690b42bc909daf9e1c6d3a767a05be82d3c2ac331
---

# Description

The Apport Error Reporting Service automatically generates crash reports for debugging.[^cis-policy]

# Rationale

Apport collects potentially sensitive data, such as core dumps, stack traces, and log files. They can contain passwords, credit card numbers, serial numbers, and other private material.[^cis-policy]

# Remediation

```text
Edit /etc/default/apport and add or edit the enabled parameter to equal 0: enabled=0 Run the following commands to stop and disable the apport service # systemctl stop apport.service # systemctl --now disable apport.service -- OR -Run the following command to remove the apport package: # apt purge apport Default Value: enabled=1.
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38531.
