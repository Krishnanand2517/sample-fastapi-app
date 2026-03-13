from typing import List

from sample_fastapi_app.models import Todo
from sample_fastapi_app.schemas import TodoCreate

todos: List[Todo] = []


def get_todos() -> List[Todo]:
    return todos


def create_todo(todo_data: TodoCreate) -> Todo:
    new_todo = Todo(
        id=len(todos) + 1,
        title=todo_data.title,
    )

    todos.append(new_todo)
    return new_todo
