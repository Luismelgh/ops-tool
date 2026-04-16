# ops-tool

Starter repository.

This repo is ready to be selected in Cursor.

## Modular automation scaffold

This repository now includes a basic modular automation system:

- `agents/`: reusable automation components
- `scripts/`: terminal-runnable entry points
- `config/`: configuration files for scripts/agents

### Run the API automation script

```bash
chmod +x scripts/run_api_call.py
./scripts/run_api_call.py
```

You can also pass a custom config file:

```bash
./scripts/run_api_call.py --config config/api_config.json
```
