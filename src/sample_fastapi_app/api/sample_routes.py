from fastapi import APIRouter

from sample_fastapi_app.schemas import TodoCreate, TodoResponse
from sample_fastapi_app.service import create_todo, get_todos

router = APIRouter(prefix="/todos", tags=["tags"])


@router.get("/", response_model=list[TodoResponse])
def list_todos():
    return get_todos()


@router.post("/", response_model=TodoResponse)
def add_todo(todo: TodoCreate):
    return create_todo(todo)
