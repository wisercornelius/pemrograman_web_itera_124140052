import pytest
from pyramid_user_order import main
from pyramid_user_order.models import Base
from sqlalchemy import create_engine
from webtest import TestApp


@pytest.fixture
def app(tmp_path, monkeypatch):
    database = tmp_path / "test.sqlite"
    database_url = f"sqlite:///{database.as_posix()}"
    monkeypatch.setenv("DATABASE_URL", database_url)
    engine = create_engine(database_url)
    Base.metadata.create_all(engine)
    wsgi_app = main({}, **{"sqlalchemy.url": database_url})
    test_app = TestApp(wsgi_app)
    yield test_app
    engine.dispose()


def test_create_and_read_user(app):
    response = app.post_json("/api/users", {"name": "Ayu", "email": "ayu@example.com"}, status=200)
    user_id = response.json["id"]
    assert response.json["name"] == "Ayu"
    assert app.get(f"/api/users/{user_id}").json["email"] == "ayu@example.com"


def test_create_order_and_list_with_related_user(app):
    user = app.post_json("/api/users", {"name": "Bima", "email": "bima@example.com"}).json
    app.post_json("/api/orders", {"user_id": user["id"], "item": "Buku", "quantity": 2, "total": "50000.00"})
    orders = app.get("/api/orders").json
    assert len(orders) == 1
    assert orders[0]["user"]["name"] == "Bima"


def test_validation_rejects_invalid_user(app):
    response = app.post_json("/api/users", {"name": "", "email": "bad-email"}, status=400)
    assert response.json["error"] == "Data tidak valid"
