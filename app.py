from flask import Flask, jsonify

app = Flask(__name__)

ROOMS = [
    {"id": 1, "type": "Deluxe King", "price": 1880},
    {"id": 2, "type": "Royale Suite", "price": 2680},
]


@app.get("/api/rooms")
def list_rooms():
    return jsonify(ROOMS)


if __name__ == "__main__":
    app.run(port=5000)
