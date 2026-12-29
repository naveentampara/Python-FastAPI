from fastapi import FastAPI
from routes import todos, auth, admin
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(todos.router, tags=["Todos"], prefix="/todos") 
app.include_router(auth.router, tags=["Auth"], prefix="/auth") 
app.include_router(admin.router, tags=["Admin"], prefix="/admin") 