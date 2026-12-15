import os

import requests

BASE_URL = os.environ.get("BASE_URL", "http://127.0.0.1:5000")


def test_racine():
    response = requests.get(f"{BASE_URL}/", timeout=5)
    assert response.status_code == 200
    assert response.text == "Hello World!"


def test_ajout_item():
    response = requests.post(f"{BASE_URL}/items", json={"name": "Casque"}, timeout=5)
    assert response.status_code == 201
    item = response.json()["item"]
    assert item["name"] == "Casque"

    # L'item ajouté doit apparaître dans la liste
    items = requests.get(f"{BASE_URL}/items", timeout=5).json()
    assert item in items


def test_suppression_item():
    # On crée un item, puis on le supprime
    response = requests.post(f"{BASE_URL}/items", json={"name": "Webcam"}, timeout=5)
    item = response.json()["item"]

    response = requests.delete(f"{BASE_URL}/items/{item['id']}", timeout=5)
    assert response.status_code == 200

    # L'item supprimé ne doit plus être dans la liste
    items = requests.get(f"{BASE_URL}/items", timeout=5).json()
    assert item not in items