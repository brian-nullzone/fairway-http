# Client

`Client(endpoint, timeout_s=2.0)` POSTs JSON with `send(body)` (also available as `post` for a single attempt).

On failure `send` retries using `RetryPolicy` / `retry.next_delay`. `post` does not retry.
