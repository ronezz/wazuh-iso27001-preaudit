---
type: Check
title: 5.4.2 Ensure lockout for failed password attempts is configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38662.
ids:
  cis: 5.4.2
  wazuh_check: 38662
  cis_csc_v8:
  - '6.2'
  cis_csc_v7:
  - '16.7'
  mitre_techniques:
  - T1110
  - T1110.001
  - T1110.003
  mitre_tactics:
  - TA0006
  mitre_mitigations:
  - M1027
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: c3c8eec6a56fe23b1a9c139a7b87f0fbc6915c14dae6797cb7424abbae448f6d
---

# Description

Lock out users after n unsuccessful consecutive login attempts. The first sets of changes are made to the common PAM configuration files. The second set of changes are applied to the program specific PAM configuration file. The second set of changes must be applied to each program that will lock out users. Check the documentation for each secondary program for instructions on how to configure them to work with PAM. All configuration of faillock is located in /etc/security/faillock.conf and well commented. - deny - Deny access if the number of consecutive authentication failures for this user during the recent interval exceeds n tries. - fail_interval - The length of the interval, in seconds, during which the consecutive authentication failures must happen for the user account to be locked out - unlock_time - The access will be re-enabled after n seconds after the lock out. The value 0 has the same meaning as value never - the access will not be re-enabled without resetting the faillock entries by the faillock command. Set the lockout number and unlock time in accordance with local site policy.[^cis-policy]

# Rationale

Locking out user IDs after n unsuccessful consecutive login attempts mitigates brute force password attacks against your systems.[^cis-policy]

# Impact

It is critical to test and validate any PAM changes before deploying. Any misconfiguration could cause the system to be inaccessible.[^cis-policy]

# Remediation

```text
NOTE: Pay special attention to the configuration. Incorrect configuration can cause system lock outs. This is example configuration. You configuration may differ based on previous changes to the files. Common auth Edit /etc/pam.d/common-auth and ensure that faillock is configured. Note: It is critical to understand each line and the relevant arguments for successful implementation. The order of these entries is very specific. The pam_faillock.so lines surround the pam_unix.so line. The comment "Added to enable faillock" is shown to highlight the additional lines and their order in the file. # here are the per-package modules (the "Primary" block) auth required pam_faillock.so preauth # Added to enable faillock auth [success=1 default=ignore] pam_unix.so nullok auth [default=die] pam_faillock.so authfail # Added to enable faillock auth sufficient pam_faillock.so authsucc # Added to enable faillock # here's the fallback if no module succeeds auth requisite pam_deny.so # prime the stack with a positive return value if there isn't one already; # this avoids us returning an error just because nothing sets a success code # since the modules above will each just jump around auth required pam_permit.so # and here are more per-package modules (the "Additional" block) auth optional pam_cap.so # end of pam-auth-update config Common account Edit /etc/pam.d/common-account and ensure that the following stanza is at the end of the file. account required pam_faillock.so Fail lock configuration Edit /etc/security/faillock.conf and configure it per your site policy. Example: deny = 4 fail_interval = 900 unlock time = 600
```

# Mappings

- CIS Controls v8: [6.2](../safeguards/csc-v8-6.2.md)
- MITRE ATT&CK techniques: T1110, T1110.001, T1110.003
- MITRE ATT&CK mitigations: M1027

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38662.
