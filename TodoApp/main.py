from fastapi import FastAPI
from routes import todos, auth, admin


app = FastAPI()

app.include_router(todos.router, tags=["Todos"], prefix="/todo") 
app.include_router(auth.router, tags=["Auth"], prefix="/auth") 
app.include_router(admin.router, tags=["Admin"], prefix="/admin") 