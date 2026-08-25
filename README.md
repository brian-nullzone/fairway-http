# fairway-http

Small Python helper for POSTing JSON from worker processes. Not a hosted service — you point it at your own endpoint.

## Install

```bash
pip install -e .
```

## Usage

```python
from fairway_http import Client

client = Client(endpoint="http://127.0.0.1:9090/v1/ack")
client.send({"payment_id": "p-1", "status": "acked"})
```

## Development

```bash
pip install -e ".[dev]"
python -m pytest -q
```

See `CONTRIBUTING.md`.

## Layout

```
src/fairway_http/   client
scripts/            local checks
tests/
docs/
```
