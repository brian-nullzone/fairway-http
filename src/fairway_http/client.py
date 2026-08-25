from __future__ import annotations

import json
import time
import urllib.request
from dataclasses import dataclass, field

from .retry import RetryPolicy


@dataclass
class Client:
    endpoint: str
    timeout_s: float = 2.0
    retry: RetryPolicy = field(default_factory=RetryPolicy)

    def send(self, body: dict) -> bool:
        """POST JSON, retrying on OSError as documented."""
        attempts = max(1, int(self.retry.attempts))
        for i in range(1, attempts + 1):
            if self.post(body):
                return True
            if i < attempts:
                time.sleep(self.retry.delay_for(i))
        return False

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
