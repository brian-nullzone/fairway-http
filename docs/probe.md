# Probe

`endpoint_up(url=None)` checks that the collector is reachable before the worker starts posting.

Default URL is `http://127.0.0.1:9090/health`. In production pass the health URL from config (same host as `Client.endpoint`).

Uses stdlib `urllib` so the URL is never passed to a shell.
