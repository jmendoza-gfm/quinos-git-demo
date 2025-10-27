import pytest
from app import create_app
import json

@pytest.fixture()
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health(client):
    rv = client.get("/health")
    assert rv.status_code == 200
    data = json.loads(rv.data)
    assert data["status"] == "ok"

def test_home_page(client):
    rv = client.get("/")
    assert rv.status_code == 200
    assert b"Simplified Metrics Dashboard" in rv.data

def test_chart_page(client):
    rv = client.get("/chart")
    assert rv.status_code == 200
    assert b"Interactive Charts" in rv.data

def test_metrics_api(client):
    rv = client.get("/api/metrics")
    assert rv.status_code == 200
    data = json.loads(rv.data)
    assert "name" in data
    assert "points" in data

def test_chart_data_api(client):
    rv = client.get("/api/chart-data")
    assert rv.status_code == 200
    # Should return valid JSON for Bokeh chart
    data = json.loads(rv.data)
    assert isinstance(data, dict)