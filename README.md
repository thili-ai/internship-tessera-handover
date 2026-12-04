# LedgerLoop handover assistant

Tessera Systems has taken over LedgerLoop, a billing engine. Build an assistant that answers the team's questions from the documents in `docs/`.

## Setup
```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt            # enough for the tests
pip install -r requirements-model.txt      # the real embedding model, for running the assistant
python -m pytest -q
```
`docs/` and `instance.yaml` are added to your repository for you. Do not edit them, the tests or the workflow.

## Layout
`assistant/types.py` and `assistant/embed.py` are given. You write the rest, one ticket at a time.
