---
type: Check
title: 3.5.1.3 Ensure ufw service is enabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38575.
ids:
  cis: 3.5.1.3
  wazuh_check: 38575
  cis_csc_v8:
  - '4.4'
  - '4.5'
  cis_csc_v7:
  - '9.4'
  mitre_techniques:
  - T1562
  - T1562.004
  mitre_tactics:
  - TA0005
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 0ff75ac2a0a1c4b48d957373a73ac54e6473748b839ed686eacdf3f259cef418
---

# Description

UncomplicatedFirewall (ufw) is a frontend for iptables. ufw provides a framework for managing netfilter, as well as a command-line and available graphical user interface for manipulating the firewall. Notes: When running ufw enable or starting ufw via its initscript, ufw will flush its chains. This is required so ufw can maintain a consistent state, but it may drop existing connections (eg ssh). ufw does support adding rules before enabling the firewall. Run the following command before running ufw enable. # ufw allow proto tcp from any to any port 22 The rules will still be flushed, but the ssh port will be open after enabling the firewall. Please note that once ufw is 'enabled', ufw will not flush the chains when adding or removing rules (but will when modifying a rule or changing the default policy) By default, ufw will prompt when enabling the firewall while running under ssh. This can be disabled by using ufw --force enable.[^cis-policy]

# Rationale

The ufw service must be enabled and running in order for ufw to protect the system.[^cis-policy]

# Impact

Changing firewall settings while connected over network can result in being locked out of the system.[^cis-policy]

# Remediation

```text
Run the following command to unmask the ufw daemon: # systemctl unmask ufw.service Run the following command to enable and start the ufw daemon: # systemctl --now enable ufw.service active Run the following command to enable ufw: # ufw enable
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004

# References

- http://manpages.ubuntu.com/manpages/precise/en/man8/ufw.8.html

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38575.
