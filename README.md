# Homelab

A privacy-first, self-hosted homelab built around Proxmox VE.

This repository contains two things:

1. **Personal lab documentation** — a sanitised record of the architecture, services, operational procedures and lessons learned.
2. **Reusable tools and examples** — scripts, templates and documentation that other homelab owners can adapt.

> This is a living project. Hardware, service versions and topology may change. Check the documentation and examples before applying anything to your own environment.

## Principles

- Local-first and privacy-conscious by default.
- Prefer open-source and self-hosted services.
- Keep infrastructure understandable and recoverable.
- Automate repeatable maintenance tasks.
- Never commit credentials, private keys, personal data or production backups.

## High-level architecture

```text
                         Local network
                              |
                       Router / Firewall
                              |
                         Proxmox VE
                              |
          +-------------------+-------------------+
          |                   |                   |
       Home Assistant      Tailscale          Debian / Docker
          VM                 VM                    VM
                                                   |
                                      +------------+-----------+
                                      |            |           |
                                   Immich      Nextcloud    Other apps

                       Monitoring container
                       +----------------------+
                       | Uptime Kuma          |
                       | Beszel Hub           |
                       | Backup status checks |
                       +----------------------+
```

The diagram is conceptual and intentionally omits private addresses, hostnames and access details.

## Repository layout

```text
docs/             Architecture, inventory, operations and recovery guides
proxmox/          Proxmox notes, backup and maintenance scripts
home-assistant/   Sanitised Home Assistant examples and documentation
docker/           Compose templates and service deployment notes
monitoring/       Monitoring configuration examples and runbooks
network/          Network and remote-access documentation
backups/          Backup policy, verification and restore procedures
scripts/          Reusable helper scripts
assets/           Sanitised diagrams and screenshots
.github/          Issue templates, pull request template and CI
```

## Getting started

1. Read [the architecture overview](docs/architecture.md).
2. Review [the service inventory](docs/service-inventory.md).
3. Read [the security guidance](SECURITY.md) before adding files.
4. Copy `.env.example` to `.env` only when a tool needs local settings. `.env` is ignored by Git.
5. Test scripts in a non-production environment before using them on your host.

## Current service inventory

See [docs/service-inventory.md](docs/service-inventory.md). Service details are kept deliberately generic where publishing exact topology would create unnecessary exposure.

## Tools

- [Proxmox backup freshness report](scripts/proxmox/backup-freshness.py) — reports whether the newest matching backup file is within a configurable age.
- [HTTP health check](scripts/healthcheck/http-check.sh) — a small dependency-free endpoint check.

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md). Please keep contributions reproducible, documented and free of secrets or personal data.

## Security

Please do not publish vulnerabilities, credentials, private endpoints or personal information in public issues. See [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
