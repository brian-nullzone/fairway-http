"""Collector reachability check before a worker starts posting."""

from __future__ import annotations

import urllib.error
import urllib.request


def _default_probe() -> str:
    return "http://127.0.0.1:9090/health"


def endpoint_up(url: str | None = None) -> bool:
    target = url or _default_probe()
    req = urllib.request.Request(
        target,
        headers={"User-Agent": "fairway-http/0.1.0"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=2.0) as resp:
            resp.read(64)
        return True
    except (OSError, urllib.error.URLError):
        return False
