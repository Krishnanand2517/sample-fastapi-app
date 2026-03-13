from fastapi import FastAPI

from sample_fastapi_app.api.sample_routes import router

app = FastAPI(title="Todo API")

app.include_router(router)
