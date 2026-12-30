# Architecture overview

## Design goals

- Run core services locally wherever practical.
- Separate workloads into VMs and containers according to operational needs.
- Keep remote access deliberate and authenticated.
- Monitor availability and backup freshness.
- Make restoration possible without relying on a single application or disk.

## Compute

The current lab is centred on a small-form-factor Proxmox VE host. Workloads are separated by purpose:

| Workload | Role |
|---|---|
| Home Assistant VM | Smart-home management |
| Tailscale VM | Private remote access / network connectivity |
| Debian + Docker VM | Containerised applications |
| Monitoring LXC | Availability and host/service monitoring |
| Backup-related VM/service | File and application recovery workflows |

This table is a role-level overview, not a complete network map.

## Storage

Storage is split between system/application storage and a separate local data/backup disk where appropriate. Exact mount points, serial numbers and filesystem identifiers are intentionally not published.

## Network and trust boundaries

Document VLANs, firewall rules and remote-access paths here only after sanitising the details. Do not publish real public addresses, router credentials, internal DNS zones or access URLs.

## Update process

1. Read release notes for the hypervisor and critical applications.
2. Confirm recent backups and that backup files are readable.
3. Update one layer at a time.
4. Verify service health after each change.
5. Record any manual recovery steps in `docs/operations/`.
