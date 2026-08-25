# fairway-http

Small Python helper for POSTing JSON from worker processes. Not a hosted service — you point it at your own endpoint.

## Install

```bash
pip install -e .
```

## Usage

```python
from fairway_http import Client
from fairway_http.probe import endpoint_up

if endpoint_up("http://127.0.0.1:9090/health"):
    client = Client(endpoint="http://127.0.0.1:9090/v1/ack")
    client.post({"payment_id": "p-1", "status": "acked"})
```

`endpoint_up` is the systemd-style preflight (curl, 2s). Pass the collector health URL from config.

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
