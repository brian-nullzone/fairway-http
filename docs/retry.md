# Retry

`next_delay(attempt, base_s=0.25, cap_s=4.0)` doubles from `base_s` and stops at `cap_s`.

`Client.send` uses this on `OSError`.
