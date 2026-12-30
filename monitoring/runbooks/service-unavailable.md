# Service unavailable runbook

1. Check whether the host is reachable from the local network.
2. Check VM/LXC state in Proxmox.
3. Check the service/container status on the relevant guest.
4. Review recent logs, removing secrets before sharing.
5. Check disk space and filesystem status.
6. Restart only after identifying a likely cause and considering data integrity.
7. Record the cause and resolution without publishing private details.
