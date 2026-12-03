from app.main import create_app


def client():
    return create_app().test_client()


def test_health():
    assert client().get("/health").get_json() == {"status": "ok"}


def test_list_devices():
    devices = client().get("/devices").get_json()
    assert len(devices) == 3
