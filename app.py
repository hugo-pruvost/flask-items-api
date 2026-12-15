import os

from flask import Flask, jsonify, request

app = Flask(__name__)

# Items factices, gardés en mémoire
items = [
    {"id": 1, "name": "Clavier"},
    {"id": 2, "name": "Souris"},
]


@app.get("/")
def home():
    return "Hello World!"


@app.get("/items")
def get_items():
    return jsonify(items)


@app.post("/items")
def add_item():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data.get("name"):
        return jsonify({"error": "Le champ 'name' est obligatoire"}), 400

    new_id = max((item["id"] for item in items), default=0) + 1
    item = {"id": new_id, "name": data["name"]}
    items.append(item)
    return jsonify({"message": "Item ajouté", "item": item}), 201


# Route ajoutée pour pouvoir tester la suppression (étape 2)
@app.delete("/items/<int:item_id>")
def delete_item(item_id):
    for item in items:
        if item["id"] == item_id:
            items.remove(item)
            return jsonify({"message": "Item supprimé"})
    return jsonify({"error": "Item introuvable"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))