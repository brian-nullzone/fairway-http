# Probe

`endpoint_up(url=None)` checks that the collector is reachable before the worker starts posting.

Default URL is `http://127.0.0.1:9090/health`. In production pass the health URL from config (same host as `Client.endpoint`).

Implementation is a short `curl -sf --max-time 2` so the check matches what systemd/k8s already use on the box.
