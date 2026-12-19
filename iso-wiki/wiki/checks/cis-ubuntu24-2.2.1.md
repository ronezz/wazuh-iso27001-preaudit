---
type: Check
title: 2.2.1 Ensure X Window System is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38551.
ids:
  cis: 2.2.1
  wazuh_check: 38551
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '2.6'
  mitre_techniques:
  - T1203
  - T1210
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
content_sha256: a02387b8216b3b1b8a9047dab81074e789271c06cbd91159e060b35c58bf9727
---

# Description

The X Window System provides a Graphical User Interface (GUI) where users can have multiple windows in which to run programs and various add on. The X Windows system is typically used on workstations where users login, but not on servers where users typically do not login.[^cis-policy]

# Rationale

Unless your organization specifically requires graphical login access via X Windows, remove it to reduce the potential attack surface.[^cis-policy]

# Impact

Many Linux systems run applications which require a Java runtime. Some Linux Java packages have a dependency on specific X Windows xorg-x11-fonts. One workaround to avoid this dependency is to use the "headless" Java packages for your specific Java runtime, if provided by your distribution.[^cis-policy]

# Remediation

```text
Remove the X Windows System packages: apt purge xserver-xorg*
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1210, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38551.
