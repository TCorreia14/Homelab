# Service inventory

This inventory describes service purpose, not credentials or private endpoints.

| Service | Deployment | Purpose | Data / state |
|---|---|---|---|
| Proxmox VE | Bare metal | Hypervisor and VM/LXC management | Host configuration and VM disks |
| Home Assistant | VM | Smart-home platform | Configuration, automations and history |
| Tailscale | VM | Private remote access | Node identity and network settings |
| Immich | Docker | Photo and video management | Uploads, database and machine-learning state |
| Nextcloud | VM / deployment-specific | File synchronisation and access | User files, database and application config |
| Uptime Kuma | LXC | Availability monitoring | Monitor definitions and status history |
| Beszel | LXC + agents | Host and container metrics | Metrics and agent configuration |

## Maintenance notes

- Keep application data and databases included in backup planning.
- A VM backup does not automatically guarantee that externally mounted application data is protected.
- Document dependencies between services before changing VM/LXC placement.
- Keep actual IP addresses, URLs, usernames and device IDs in a private inventory, not this public file.
