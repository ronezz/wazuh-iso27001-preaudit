---
type: Check
title: 1.1.7.1 Ensure separate partition exists for /home.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38519.
ids:
  cis: 1.1.7.1
  wazuh_check: 38519
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1499
  - T1499.001
  mitre_tactics:
  - TA0005
  mitre_mitigations:
  - M1038
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 9860cb89a9a4d6aefe61486dcf8346827bfcebb56c0952e37c210f387426e2b8
---

# Description

The /home directory is used to support disk storage needs of local users.[^cis-policy]

# Rationale

The reasoning for mounting /home on a separate partition is as follow. Protection from resource exhaustion The default installation only creates a single / partition. Since the /home directory contains user generated data, there is a risk of resource exhaustion. It will essentially have the whole disk available to fill up and impact the system as a whole. In addition, other operations on the system could fill up the disk unrelated to /home and impact all local users. Fine grained control over the mount Configuring /home as its own file system allows an administrator to set additional mount options such as noexec/nosuid/nodev. These options limits an attackers ability to create exploits on the system. In the case of /home options such as usrquota/grpquota may be considered to limit the impact that users can have on each other with regards to disk resource exhaustion. Other options allow for specific behavior. See man mount for exact details regarding filesystem-independent and filesystem-specific options. Protection of user data As /home contains user data, care should be taken to ensure the security and integrity of the data and mount point.[^cis-policy]

# Impact

Resizing filesystems is a common activity in cloud-hosted servers. Separate filesystem partitions may prevent successful resizing, or may require the installation of additional tools solely for the purpose of resizing operations. The use of these additional tools may introduce their own security considerations.[^cis-policy]

# Remediation

```text
For new installations, during installation create a custom partition setup and specify a separate partition for /home. For systems that were previously installed, create a new partition and configure /etc/fstab as appropriate.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1499, T1499.001
- MITRE ATT&CK mitigations: M1038

# References

- http://tldp.org/HOWTO/LVM-HOWTO/

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38519.
