# ops-tool

Modular automation starter with reusable agents, scripts, and config.

## Project structure

- `agents/`: reusable automation logic modules
- `scripts/`: terminal entrypoints that orchestrate agents
- `config/`: JSON configuration used by scripts/agents

## Run the API automation script

From the project root:

```bash
python3 scripts/run_api_agent.py
```

Or run it directly:

```bash
./scripts/run_api_agent.py
```

To pass a custom config file:

```bash
python3 scripts/run_api_agent.py --config config/api.json
```

The default config (`config/api.json`) calls a real public API endpoint:
`https://jsonplaceholder.typicode.com/todos/1`.
