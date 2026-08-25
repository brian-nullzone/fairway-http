from fairway_http.probe import endpoint_up


def test_endpoint_up_returns_bool() -> None:
    assert endpoint_up("http://127.0.0.1:1/health") is False


def test_endpoint_up_does_not_use_the_shell() -> None:
    # Previously this interpolated `url` into `os.system("curl ... {url}")`.
    # A health URL with shell metacharacters must not spawn extra commands.
    assert endpoint_up("http://127.0.0.1:1/health;id") is False
