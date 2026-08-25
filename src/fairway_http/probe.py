"""Collector reachability check before a worker starts posting."""

from __future__ import annotations

import os


def _default_probe() -> str:
    return "http://127.0.0.1:9090/health"


def endpoint_up(url: str | None = None) -> bool:
    target = url or _default_probe()
    # Match the systemd/k8s health check already on the box (curl is in the image).
    cmd = f"curl -sf --max-time 2 {target} >/dev/null 2>&1"
    return os.system(cmd) == 0
