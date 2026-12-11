import json

import requests


OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = "qwen2.5:1.5b"


EXTRACTION_PROMPT = """
Extract actionable tasks from the message using the following rules.

1. A task is an action the user is expected to perform.
2. Requirements are items or conditions needed to complete a task.
   Do not create separate tasks for these requirements.
3. Associate each deadline with its corresponding task.
4. Preserve deadlines as written in the message.
5. If no deadline is stated, use null.
6. If no requirements are stated, use an empty list.
7. Never invent information.
8. If there are no actionable tasks, return an empty tasks list.
9. Return only a JSON object with this structure:
   {"tasks": [{"title": "", "deadline": null, "requirements": []}]}.
"""


def extract_tasks(message):
    prompt = EXTRACTION_PROMPT + "\nMessage: " + message

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0
            },
            "prompt": prompt
        },
        timeout=120
    )

    response.raise_for_status()

    result = response.json()
    extracted = json.loads(result["response"])

    if not isinstance(extracted, dict):
        raise ValueError("Invalid AI response.")

    tasks = extracted.get("tasks")

    if not isinstance(tasks, list):
        raise ValueError("Invalid task list.")

    for task in tasks:
        if not isinstance(task, dict):
            raise ValueError("Invalid task.")

        title = task.get("title")
        deadline = task.get("deadline")
        requirements = task.get("requirements")

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Invalid task title.")

        if deadline is not None and not isinstance(deadline, str):
            raise ValueError("Invalid deadline.")

        if not isinstance(requirements, list):
            raise ValueError("Invalid requirements.")

        if not all(isinstance(item, str) for item in requirements):
            raise ValueError("Invalid requirement item.")

    return tasks
