from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.home_routes import router as home_router
from routers.auth_routes import router as auth_router
from routers.user_route import router as user_router
from configs.database import Base,engine
from models.user import User
from configs.constants import ALLOW_CREDENTIALS,ALLOW_HEADERS,ALLOW_METHODS,ALLOW_ORIGINS,APP_DESCRIPTION,APP_TITLE,APP_VERSION,API_VERSION,API,AUTH
from middlewares.auth_middleware import AuthMiddleware



app:FastAPI = FastAPI(
    title=APP_TITLE,
    description=APP_DESCRIPTION,
    version=APP_VERSION
)


Base.metadata.create_all(bind=engine)

app.add_middleware(AuthMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOW_ORIGINS,
    allow_credentials=ALLOW_CREDENTIALS,
    allow_methods=ALLOW_METHODS,
    allow_headers=ALLOW_HEADERS,
)


PREFIX:str = f"{API}/{API_VERSION}"
AUTH_PREFIX:str = f"{PREFIX}/{AUTH}"


app.include_router(home_router)
app.include_router(auth_router, prefix=AUTH_PREFIX)
app.include_router(user_router,prefix=PREFIX)
