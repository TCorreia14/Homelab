# Maintenance checklist

## Weekly

- [ ] Review Proxmox backup job results.
- [ ] Confirm backup files are present and recent.
- [ ] Review Uptime Kuma alerts.
- [ ] Check available storage on hypervisor and application hosts.
- [ ] Review pending updates for critical services.

## Monthly

- [ ] Test a restore of a non-critical file or service.
- [ ] Review users, tokens and remote-access devices.
- [ ] Check SMART / disk health alerts.
- [ ] Review repository for accidentally committed sensitive data.
- [ ] Update service inventory and architecture documentation.

## Before a major update

1. Confirm a recent backup exists.
2. Verify sufficient free space.
3. Read upstream release notes.
4. Record current versions.
5. Update one component at a time.
6. Verify service operation and document rollback steps.
