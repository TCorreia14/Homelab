# Docker services

Keep one directory per service when sharing compose examples.

Before publishing a Compose file:

- Replace passwords and tokens with environment variable references.
- Use `.env.example` for variable names and harmless placeholders.
- Review volume paths for usernames and private mount points.
- Pin image versions where practical; document upgrade procedures.
- Never publish database contents or application upload directories.

A service-specific README should explain prerequisites, persistent data, update steps and restore steps.
