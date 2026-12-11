from flask import Flask, render_template, request, jsonify
import requests
import sqlite3

from extractor import extract_tasks
import database


app = Flask(__name__)
database.init_db()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/extract", methods=["POST"])
def extract():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request."}), 400

    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "Please enter a message."}), 400

    try:
        tasks = extract_tasks(message.strip())
        return jsonify({"tasks": tasks})

    except requests.exceptions.Timeout:
        return jsonify({
            "error": "The AI took too long to respond."
        }), 504

    except requests.exceptions.RequestException:
        return jsonify({
            "error": "Unable to connect to the AI model."
        }), 503

    except (ValueError, KeyError, TypeError):
        return jsonify({
            "error": "The AI returned an invalid response."
        }), 502


def validate_task(data):
    if not isinstance(data, dict):
        raise ValueError("Invalid task data.")

    title = data.get("title")
    deadline = data.get("deadline")
    requirements = data.get("requirements")

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title is required.")

    if deadline is not None and not isinstance(deadline, str):
        raise ValueError("Invalid deadline.")

    if not isinstance(requirements, list):
        raise ValueError("Invalid requirements.")

    if not all(isinstance(item, str) for item in requirements):
        raise ValueError("Invalid requirement item.")

    return (
        title.strip(),
        deadline.strip() or None if deadline else None,
        [item.strip() for item in requirements if item.strip()]
    )


@app.route("/api/tasks", methods=["GET"])
def list_tasks():
    return jsonify({"tasks": database.get_tasks()})


@app.route("/api/tasks", methods=["POST"])
def create_task():
    try:
        title, deadline, requirements = validate_task(
            request.get_json(silent=True)
        )

        task_id = database.save_task(
            title, deadline, requirements
        )

        return jsonify({
            "id": task_id,
            "message": "Task saved successfully."
        }), 201

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def edit_task(task_id):
    try:
        title, deadline, requirements = validate_task(
            request.get_json(silent=True)
        )

        updated = database.update_task(
            task_id, title, deadline, requirements
        )

        if not updated:
            return jsonify({"error": "Task not found."}), 404

        return jsonify({"message": "Task updated."})

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.route("/api/tasks/<int:task_id>/complete", methods=["PATCH"])
def complete_task(task_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request."}), 400

    completed = data.get("completed")

    if not isinstance(completed, bool):
        return jsonify({"error": "Invalid completion status."}), 400

    if not database.set_completed(task_id, completed):
        return jsonify({"error": "Task not found."}), 404

    return jsonify({"message": "Task status updated."})


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def remove_task(task_id):
    if not database.delete_task(task_id):
        return jsonify({"error": "Task not found."}), 404

    return jsonify({"message": "Task deleted."})


@app.errorhandler(sqlite3.Error)
def handle_database_error(error):
    return jsonify({"error": "A database error occurred."}), 500


if __name__ == "__main__":
    app.run()
