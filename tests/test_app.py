import pytest
import requests

BASE_URL = "http://localhost:5000"

def test_health_check():
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200

def test_create_note_empty():
    response = requests.post(f"{BASE_URL}/notes", json={})
    assert response.status_code == 400