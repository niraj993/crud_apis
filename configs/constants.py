from typing import List

MESSAGE = "Message"
ERROR = "error"
DATA = "data"
HOME = "home"
AUTH = "auth"
API_VERSION:str = "v1"
API:str = "/api"
USER = "user"

USERS_TABLE:str = "users"
USER_ID = "user_id"
EMAIL_ID = "email_id"
ACCESS_TOKEN = "access_token"
REFRESH_TOKEN = "refresh_token"
STATUS_CODE:str = "status_code"

PUBLIC_PATHS = [
    "/login",
    "/register",
    "/refresh-token",
    "/docs",
    "/openapi.json"
]

AUTHORIZATION = "Authorization"
BEARER = "Bearer "

HOME_END_DESCRIPTION:str = "This endpoint is used to check if the server is running properly."
HEALTH_CHECK_DESCRIPTION:str = "Returns a simple success response to confirm that the API server is healthy and running."

REGISTER_SUMMARY = "User Registration Endpoint"
LOGIN_SUMMARY = "User Login Endpoint"

REGISTER_DESCRIPTION = """
This endpoint allows a new user to register in the system.

**Functionality:**
- Accepts user registration data (full name, email, password, phone)
- Validates email uniqueness
- Hashes the password
- Creates a new user in the database
"""

LOGIN_DESCRIPTION = """
This endpoint allows an existing user to log in.

**Functionality:**
- Accepts email and password
- Verifies credentials
- Returns JWT token for authentication if successful
"""

HTTP_METHODS:List[str] = ["GET", "PUT", "DELETE"]
GET = 'GET'
POST = "POST"
PUT = "PUT"
DELETE = "DELETE"



ALLOW_ORIGINS = ["*"]      
ALLOW_CREDENTIALS = True
ALLOW_METHODS = ["*"]
ALLOW_HEADERS = ["*"]

SECRET_KEY = "$argon2id$v=19$m=65536,t=3,p=4$JcQ4R+hda83Ze++dE2LsPQ$OdPAQk86fE1szkaTRSNkD4pfvmlIfeF19gwUTz503F4"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7
EXP = "exp"

APP_TITLE = "Authentication & CRUD API"


APP_DESCRIPTION = """
This API provides core functionalities for Authentication and CRUD operations.

### Features
- User Registration & Login
- Token-based Authentication (JWT)
- Protected Routes & Session Validation
- Create, Read, Update, Delete (CRUD) operations
- Global CORS handling
- Organized router structure

### Tech Stack
- FastAPI
- SQLAlchemy or preferred DB
- JWT Authentication
- Modular Routers & Configurations
"""

APP_VERSION = "1.0.0"
