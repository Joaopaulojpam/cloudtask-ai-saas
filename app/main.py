from fastapi import FastAPI, File, UploadFile, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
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

# --- Novas rotas (Login e Upload) ---

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

@app.post("/login", tags=["Auth"])
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Simulação de login para requisitos da faculdade
    return {"access_token": form_data.username + "_token", "token_type": "bearer"}

@app.post("/upload", tags=["Files"])
def upload_file(file: UploadFile = File(...)):
    # Simulação de upload de arquivos
    return {"filename": file.filename, "status": "Upload de arquivo realizado com sucesso!"}
