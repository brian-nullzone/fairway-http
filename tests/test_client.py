from fairway_http import Client


def test_post_returns_bool() -> None:
    c = Client(endpoint="http://127.0.0.1:9/v1/ack")
    assert c.post({"payment_id": "p-1"}) is False
