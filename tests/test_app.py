from app.main import create_app


def client():
    return create_app().test_client()


def test_health():
    assert client().get("/health").get_json() == {"status": "ok"}


def test_list_devices():
    devices = client().get("/devices").get_json()
    assert len(devices) == 3


def test_search_devices_by_product_line():
    devices = client().get("/devices/search?product_line=Traction inverter").get_json()
    assert [d["serial"] for d in devices] == ["NH-INV-0001", "NH-INV-0002"]
