# Backup strategy

## Principles

- Back up application data, databases and configuration—not only VM definitions.
- Keep backup storage failure domains separate where possible.
- Monitor backup completion and freshness.
- Test restores periodically.
- Document encryption and key recovery privately.

## Service-specific planning

| Service | What to protect |
|---|---|
| Proxmox | Host configuration and VM/LXC backups |
| Immich | Upload/library data, database and required config |
| Nextcloud | User data, database and configuration |
| Home Assistant | Full backups and any external dependencies |
| Monitoring | Configuration and data if history is important |

A backup job reporting success does not prove that an application can be restored. Test recovery.
