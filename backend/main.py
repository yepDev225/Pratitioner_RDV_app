from fastapi import FastAPI
from database.database import init_db
from routes import auth_routes, pratitioner_routes, other_routes
from fastapi.middleware.cors import CORSMiddleware

origin = ["http://127.0.0.1:5500"]

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_credentials = True,
    allow_origins = origin,
    allow_headers =['*'],
    allow_methods=['*']

)

@app.on_event("startup")
def db_init():
    init_db()

app.include_router(auth_routes.route)
app.include_router(pratitioner_routes.route)
app.include_router(other_routes.route)
@app.get("/")
async def welcome():
    return "welcome to rdv app api"