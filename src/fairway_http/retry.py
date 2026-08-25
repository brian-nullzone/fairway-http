from __future__ import annotations

from dataclasses import dataclass


def next_delay(attempt: int, base_s: float = 0.25, cap_s: float = 4.0) -> float:
    if attempt < 1:
        return base_s
    delay = base_s * (2 ** (attempt - 1))
    return cap_s if delay > cap_s else delay


@dataclass
class RetryPolicy:
    """Backoff used by Client.send. post() stays single-shot."""

    attempts: int = 3
    base_s: float = 0.25
    cap_s: float = 4.0

    def delay_for(self, attempt: int) -> float:
        return next_delay(attempt, self.base_s, self.cap_s)
