from flask import Flask, request, jsonify
import redis
import os

app = Flask(__name__)

r = redis.Redis(host='192.168.10.3', port=6379, decode_responses=True)

@app.route('/student', methods=['POST'])
def add_student():
    data = request.json
    r.set(data['id'], data['name'])
    return jsonify({"message": "Student Added", "id": data['id']})

@app.route('/student/<id>', methods=['GET'])
def get_student(id):
    name = r.get(id)
    if name:
        return jsonify({"id": id, "name": name})
    return jsonify({"error": "Not Found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)