---
type: Check
title: 1.4.2 Ensure permissions on bootloader config are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38528.
ids:
  cis: 1.4.2
  wazuh_check: 38528
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1542
  mitre_tactics:
  - TA0005
  - TA0007
  mitre_mitigations:
  - M1022
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 1468305b63a1fea717dcaaa437751bbad25d2053f5ce9d3462e0352457910107
---

# Description

The grub configuration file contains information on boot settings and passwords for unlocking boot options.[^cis-policy]

# Rationale

Setting the permissions to read and write for root only prevents non-root users from seeing the boot parameters or changing them. Non-root users who read the boot parameters may be able to identify weaknesses in security upon boot and be able to exploit them.[^cis-policy]

# Remediation

```text
Run the following commands to set permissions on your grub configuration: # chown root:root /boot/grub/grub.cfg # chmod u-wx,go-rwx /boot/grub/grub.cfg Additional Information: This recommendation is designed around the grub bootloader, if LILO or another bootloader is in use in your environment enact equivalent settings. Replace /boot/grub/grub.cfg with the appropriate grub configuration file for your environment.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1542
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38528.
