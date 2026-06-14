from fastapi import FastAPI
from .db.database import engine, Base
from .api import routes_tasks

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CloudTask AI SaaS",
    description="Mini SaaS de gerenciamento de tarefas",
    version="1.0.0"
)

# Health check route
@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok", "message": "CloudTask AI SaaS is running!"}

# Root route
@app.get("/", tags=["Health"])
def read_root():
    return {"message": "Welcome to CloudTask AI SaaS API. Go to /docs for the Swagger UI."}

# Include tasks router
app.include_router(routes_tasks.router, tags=["Tasks"])
