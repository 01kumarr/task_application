from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import json
from pathlib import Path

# define the file path (resolve with parent)

FILE_PATH = Path(__file__).resolve().parent.parent / "files/task.json"


@api_view(["POST", "GET"])
def my_api(request):
    """
    This is a test API
    """
    print("Hello World")
    return Response("Hello, from Django")

# define read and write function
def read_file(file_path: Path):
    if not file_path.exists():
        return []

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read().strip()

    if not content:
        return []

    data = json.loads(content)
    return data if isinstance(data, list) else [data]


def write_file(file_path: Path, task:list[dict]):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(task, file, indent=2)


## define api-endpoints
@api_view(["GET"])
def get_task(request):
    tasks = read_file(FILE_PATH)
    return Response(tasks)


@api_view(["POST"])
def add_tasks(request):
    payload = request.data

    if not isinstance(payload, dict):
        return Response(
            {"error": "Expected a JSON object in request boady"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    tasks = read_file(FILE_PATH)
    next_id = max((item.get("id", 0) for item in tasks), default=0) + 1

    new_task = {
        "id" : payload.get("id", next_id),
        "title" : payload.get("title", ""),
        "description": payload.get("description", ""),
        "completed" : bool(payload.get("completed", False)),
        "createdAt": payload.get("createdAt", "2026-01-01"),
        "updatedAt": payload.get("updatedAt", "2026-01-01")
    }

    tasks.append(new_task)
    write_file(FILE_PATH, tasks)

    return Response(
        {"message": "file data added successfully!",
         "task": new_task
        },
        status=status.HTTP_201_CREATED
    )
