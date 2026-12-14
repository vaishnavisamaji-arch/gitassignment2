
from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = []

@app.route("/")
def home():
    return "Flask Task Manager is running!"

@app.get("/tasks")
def get_tasks():
    return jsonify(tasks)

@app.post("/tasks")
def add_task():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()

    if not title:
        return jsonify({"error": "Title is required"}), 400

    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "title": title,
        "completed": False
    }

    tasks.append(task)
    return jsonify(task), 201

@app.delete("/tasks/<int:task_id>")
def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return "", 204

    return jsonify({"error": "Task not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
