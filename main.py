from fastapi import FastAPI

from routes.auth_routes import router as auth_router
from routes.user_routes import router as user_router
from routes.role_routes import router as role_router
from routes.audit_routes import router as audit_router

app = FastAPI()
@app.get("/")
def home():

    return {
        "message": "Backend Running Successfully"
    }

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(role_router)
app.include_router(audit_router)