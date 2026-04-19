from flask import Flask, request, jsonify
from flask_cors import CORS
from collections import Counter
import os

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "FLAMES backend is running!!!.."

def flames_result(name1, name2):
    name1 = name1.lower().replace(" ", "")
    name2 = name2.lower().replace(" ", "")

    counter1 = Counter(name1)
    counter2 = Counter(name2)

    for char in list(counter1.keys()):
        if char in counter2:
            common = min(counter1[char], counter2[char])
            counter1[char] -= common
            counter2[char] -= common

            if counter1[char] == 0:
                del counter1[char]
            if counter2[char] == 0:
                del counter2[char]

    count = sum(counter1.values()) + sum(counter2.values())

    print("COUNT =", count)

    flames = ["F", "L", "A", "M", "E", "S"]

    while len(flames) > 1:
        index = (count % len(flames)) - 1

        if index >= 0:
            flames = flames[index+1:] + flames[:index]
        else:
            flames.pop()

    return flames[0]

@app.route('/flames', methods=['POST'])
def get_flames():
    data = request.get_json()

    if not data or "name1" not in data or "name2" not in data:
        return jsonify({"error": "Invalid input"}), 400

    name1 = data["name1"]
    name2 = data["name2"]

    if not name1.strip() or not name2.strip():
        return jsonify({"error": "Names cannot be empty"}), 400

    result = flames_result(name1, name2)

    meanings = {
        "F": "Friends",
        "L": "Lovers",
        "A": "Affection",
        "M": "Marriage",
        "E": "Enemies",
        "S": "Siblings"
    }

    return jsonify({
        "result": result,
        "meaning": meanings[result]
    })

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)