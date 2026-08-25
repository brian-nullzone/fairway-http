# Client

`Client(endpoint, timeout_s=2.0)` POSTs JSON with `send(body)`.

On failure `send` retries using `retry.next_delay`.
