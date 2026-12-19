---
type: Check
title: 2.2.6 Ensure NFS is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38556.
ids:
  cis: 2.2.6
  wazuh_check: 38556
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
content_sha256: cb2e3de577658b4925597430b332e1ce6badb647c3806623b6dcbc86048e4c2f
---

# Description

The Network File System (NFS) is one of the first and most widely distributed file systems in the UNIX environment. It provides the ability for systems to mount file systems of other servers through the network.[^cis-policy]

# Rationale

If the system does not export NFS shares or act as an NFS client, it is recommended that these services be removed to reduce the remote attack surface.[^cis-policy]

# Remediation

```text
Run the following command to remove nfs: # apt purge nfs-kernel-server.
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38556.
