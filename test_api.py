import os

if os.path.exists("test.db"):
    os.remove("test.db")
os.environ["DB_PATH"] = "test.db"

from fastapi.testclient import TestClient
from api import app

client = TestClient(app)


def test_wrong_phone():
    r = client.post("/book", json={"name": "Test", "phone": "123", "service": "Nails", "time": "10:00"})
    assert r.json()["ok"] == False


def test_closed_hour():
    r = client.post("/book", json={"name": "Test", "phone": "09121112233", "service": "Nails", "time": "04:00"})
    assert r.json()["ok"] == False


def test_good_booking():
    r = client.post("/book", json={"name": "Test", "phone": "09121112233", "service": "Nails", "time": "10:00"})
    assert r.json()["ok"] == True


def test_double_booking():
    r = client.post("/book", json={"name": "Test2", "phone": "09121112233", "service": "Hair", "time": "10:00"})
    assert r.json()["ok"] == False