# Infrastructure Checks

## Compose Topology
Run:

```bash
./tests/infrastructure/compose-topology.test.sh
```

Checks:
- services `frontend`, `backend`, `db` are present
- host ports `3000`, `8000`, `5432` are exposed
- required key environment values for frontend/backend are wired
