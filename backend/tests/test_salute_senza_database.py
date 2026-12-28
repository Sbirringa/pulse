"""[pulse-salute1] Il controllo di salute non deve svegliare il database (Fly lo chiama ogni 30 secondi)."""
from app.db import get_db
from app.main import app


def test_health_does_not_use_the_database(new_client):
    aperture = []

    def database_spia():
        aperture.append(1)
        yield None

    app.dependency_overrides[get_db] = database_spia
    try:
        r = new_client().get("/api/health")
    finally:
        app.dependency_overrides.pop(get_db, None)
    assert r.status_code == 200 and r.json() == {"status": "ok"}
    assert aperture == []
