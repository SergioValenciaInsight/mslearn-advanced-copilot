from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_country_cities():
    """Return the cities for a known country."""
    response = client.get("/countries/Spain")
    assert response.status_code == 200
    assert response.json() == ["Seville"]


def test_unknown_country():
    """Return the agreed error detail for an unknown country."""
    response = client.get("/countries/Unknown")
    assert response.status_code == 404
    assert response.json() == {"detail": "Country not found"}


def test_city_list_rejects_post():
    """Allow only the declared GET method on the city-list route."""
    response = client.post("/countries/Spain")
    assert response.status_code == 405


def test_city_list_route_is_in_openapi():
    """Include the city-list route in the OpenAPI paths."""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "/countries/{country}" in response.json()["paths"]


def test_monthly_average():
    """Keep the existing monthly weather response unchanged."""
    response = client.get("/countries/Spain/Seville/January")
    assert response.status_code == 200
    assert response.json() == {"high": 61, "low": 41}