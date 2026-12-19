---
type: Check
title: 1.6.1.2 Ensure AppArmor is enabled in the bootloader configuration.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38534.
ids:
  cis: 1.6.1.2
  wazuh_check: 38534
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1068
  - T1565
  - T1565.001
  - T1565.003
  mitre_tactics:
  - TA0003
  mitre_mitigations:
  - M1026
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 8713e8d9d33dfeb039ea4370bdeb840dd9d28f58be6250a4160ec8886f37f9f5
---

# Description

Configure AppArmor to be enabled at boot time and verify that it has not been overwritten by the bootloader boot parameters. Note: This recommendation is designed around the grub bootloader, if LILO or another bootloader is in use in your environment enact equivalent settings.[^cis-policy]

# Rationale

AppArmor must be enabled at boot time in your bootloader configuration to ensure that the controls it provides are not overridden.[^cis-policy]

# Remediation

```text
Edit /etc/default/grub and add the apparmor=1 and security=apparmor parameters to the GRUB_CMDLINE_LINUX= line GRUB_CMDLINE_LINUX="apparmor=1 security=apparmor" Run the following command to update the grub2 configuration: # update-grub.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1068, T1565, T1565.001, T1565.003
- MITRE ATT&CK mitigations: M1026

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38534.
