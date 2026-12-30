# Security policy

## Scope

This repository contains homelab documentation, examples and helper scripts. It is not a managed service and does not provide a security guarantee for systems that use its contents.

## Reporting a vulnerability

Please do not publish credentials, exploitable details about a live system, private IP maps or personal data in a public issue. Contact the repository maintainer privately through the contact method listed on the GitHub profile.

## Publishing checklist

Before every commit, check for:

- Passwords, API tokens, cookies and recovery codes.
- SSH private keys, certificates and private key material.
- Public IP addresses, private domain names and externally reachable admin URLs.
- Exact home address, geolocation, Wi-Fi SSIDs and device identifiers.
- Personal photos, logs, database dumps and backup archives.
- Unredacted screenshots, QR codes and configuration exports.

Use placeholders such as `192.0.2.10`, `example.invalid`, `CHANGE_ME` and `.env.example`.

If a secret is committed, removing it in a later commit is not enough. Revoke or rotate it immediately, then follow GitHub's sensitive-data removal guidance.
