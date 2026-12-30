# Proxmox backup helpers

`backup-freshness.py` checks the newest file matching a configurable glob in a backup directory.

It does **not** create, prune, verify or restore backups. It only reports file age. A recent file is not proof that the backup is valid; perform restore tests separately.

Example:

```bash
python3 scripts/proxmox/backup-freshness.py \
  --directory /mnt/backup \
  --max-age-hours 30 \
  --pattern 'vzdump-*'
```
