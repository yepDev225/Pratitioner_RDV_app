from fastapi import APIRouter
from starlette import status
from database.models import Role
route = APIRouter(
    tags=['other']
)

@route.get('/roles', status_code=status.HTTP_200_OK, response_model=list[Role])
async def get_roles():
    return [role for role in Role]