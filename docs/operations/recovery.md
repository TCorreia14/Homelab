# Recovery runbook

This is a planning template. Fill in and test the private operational details outside this public repository.

## Recovery priorities

1. Restore hypervisor access and networking.
2. Restore critical VM/LXC configuration.
3. Restore application data and databases.
4. Restore smart-home and monitoring services.
5. Verify remote access and alerting.

## Recovery checklist

- [ ] Identify the failed component and preserve remaining disks.
- [ ] Confirm which backup generation is usable.
- [ ] Restore to replacement storage or isolated test environment.
- [ ] Restore application data and matching database state.
- [ ] Verify file counts / application integrity where supported.
- [ ] Verify service health and permissions.
- [ ] Record recovery duration and missing steps.

## Private information kept elsewhere

Keep exact storage IDs, mount points, IPs, credentials, backup encryption keys and recovery codes in a secure private location. Do not add them to this repository.
