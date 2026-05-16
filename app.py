"""Simple task manager web application."""
from flask import Flask, request, jsonify

app = Flask(__name__)

tasks = []
task_id_counter = 0


@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


@app.route("/tasks", methods=["POST"])
def create_task():
    global task_id_counter
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"error": "title is required"}), 400
    task_id_counter += 1
    task = {"id": task_id_counter, "title": data["title"], "done": False}
    tasks.append(task)
    return jsonify(task), 201


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return jsonify({"message": "deleted"}), 200
    return jsonify({"error": "not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
