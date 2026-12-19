---
type: Check
title: 1.3.1 Ensure AIDE is installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38526.
ids:
  cis: 1.3.1
  wazuh_check: 38526
  cis_csc_v8:
  - '3.14'
  cis_csc_v7:
  - '14.9'
  mitre_techniques:
  - T1036
  - T1036.002
  - T1036.003
  - T1036.004
  - T1036.005
  - T1565
  - T1565.001
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 04d719916ff727316357caef0ed323eca9d15c1ea0840aa62edf74fc249db6b2
---

# Description

AIDE takes a snapshot of filesystem state including modification times, permissions, and file hashes which can then be used to compare against the current state of the filesystem to detect modifications to the system.[^cis-policy]

# Rationale

By monitoring the filesystem state compromised files can be detected to prevent or limit the exposure of accidental or malicious misconfigurations or modified binaries.[^cis-policy]

# Remediation

```text
Install AIDE using the appropriate package manager or manual installation: # apt install aide aide-common Configure AIDE as appropriate for your environment. Consult the AIDE documentation for options. Run the following commands to initialize AIDE: # aideinit # mv /var/lib/aide/aide.db.new /var/lib/aide/aide.db Additional Information: The prelinking feature can interfere with AIDE because it alters binaries to speed up their start up times. Run prelink -ua to restore the binaries to their prelinked state, thus avoiding false positives from AIDE.
```

# Mappings

- CIS Controls v8: [3.14](../safeguards/csc-v8-3.14.md)
- MITRE ATT&CK techniques: T1036, T1036.002, T1036.003, T1036.004, T1036.005, T1565, T1565.001

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38526.
