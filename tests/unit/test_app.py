import fakeredis
import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["REDIS_KLIEN"] = fakeredis.FakeRedis(server=fakeredis.FakeServer(), decode_responses=True)
    with app.test_client() as c:
        yield c
    app.config["REDIS_KLIEN"] = None

def test_health_mengembalikan_200(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"

def test_index_punya_field_wajib(client):
    data = client.get("/").get_json()
    for field in ("service", "status", "build"):
        assert field in data

def test_endpoint_tidak_dikenal_404(client):
    assert client.get("/tidak-ada").status_code == 404
