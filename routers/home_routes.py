from fastapi import APIRouter
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from configs.response_messages import SERVER_RUNNING_MESSAGE,HEALTHY_MESSAGE
from configs.constants import MESSAGE,HOME_END_DESCRIPTION,HOME,HEALTH_CHECK_DESCRIPTION
from configs.endpoints import HOME_ENDPOINT,HELTH_CHECK_ENDPOINT



router = APIRouter(tags=[HOME])


@router.get(path=HOME_ENDPOINT,description=HOME_END_DESCRIPTION)
async def home(request:Request)->JSONResponse:
    return JSONResponse(status_code=200,content={MESSAGE:SERVER_RUNNING_MESSAGE})



@router.get(path=HELTH_CHECK_ENDPOINT,description=HEALTH_CHECK_DESCRIPTION)
async def health_check(request:Request)->JSONResponse:
    return JSONResponse(status_code=200,content={MESSAGE:HEALTHY_MESSAGE})



