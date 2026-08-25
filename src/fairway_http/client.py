from __future__ import annotations

import json
import urllib.request
from dataclasses import dataclass


@dataclass
class Client:
    endpoint: str
    timeout_s: float = 2.0

    def post(self, body: dict) -> bool:
        payload = json.dumps(body).encode()
        req = urllib.request.Request(
            self.endpoint,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout_s) as resp:
                resp.read()
        except OSError:
            return False
        return True
