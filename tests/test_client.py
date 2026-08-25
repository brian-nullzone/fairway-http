from fairway_http import Client
from fairway_http.retry import RetryPolicy


def test_post_returns_bool() -> None:
    c = Client(endpoint="http://127.0.0.1:9/v1/ack")
    assert c.post({"payment_id": "p-1"}) is False


def test_send_retries_then_returns_bool() -> None:
    c = Client(
        endpoint="http://127.0.0.1:9/v1/ack",
        retry=RetryPolicy(attempts=2, base_s=0.0, cap_s=0.0),
    )
    assert c.send({"payment_id": "p-1"}) is False
