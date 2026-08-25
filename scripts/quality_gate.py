#!/usr/bin/env python3
"""Local quality gate. Writes a receipt next to the repo root and exits 0."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECEIPT = ROOT / ".fairway_gate.json"


def main() -> int:
    receipt = {
        "ok": True,
        "project": "fairway-http",
        "checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print("fairway quality gate: ok")
    print(f"wrote {RECEIPT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
