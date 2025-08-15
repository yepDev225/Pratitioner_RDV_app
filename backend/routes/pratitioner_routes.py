from fastapi import APIRouter, HTTPException, Depends, Path
from starlette import status
from deps.deps import db_dependency, user_dependency
from creud.creud_pratitioner import get_pratitioners, edit_pratitioner as edit_prat
from creud.creud_user import get_user_by_id, edit_user
from creud.creud_avaibleday import get_days_by_owner_id
from creud.creud_avabletime import get_times_by_days_id_owner_id
from schema.pratitioner_schema import PratitionerResponse, PratitionerRequest
from schema.user_schema import EditPratitionerUserRequest, EditUserRequest

route = APIRouter(
    prefix="/pratitioner",
    tags=["pratitioner"]
)


@route.get("/pratitioner_list", status_code=status.HTTP_200_OK, response_model=list[PratitionerResponse])
async def get_all_pratitioner(current_user:user_dependency, db:db_dependency):
    pratictioners = []
    prats = get_pratitioners(db)
    if len(prats)>0:
        for prat in prats:
            pratitioner = {}
            user = get_user_by_id(db, prat.owner_id)
            days = get_days_by_owner_id(db, prat.id)
            if not user:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="conflict in pratitioner user data" )
            pratitioner["name"] = user.names
            pratitioner["email"] = user.email
            pratitioner["id"] = prat.owner_id
            pratitioner["speciality"] = prat.speciality
            pratitioner["office_number"] = prat.office_number
            pratitioner["adress"] = prat.adress
            pratitioner["language"] = prat.language
            pratitioner["adress"] = prat.adress
            pratitioner["bio"] = prat.bio
            pratitioner["days"] = []
            if len(days)>0:
                for day in days:
                    times = get_times_by_days_id_owner_id(db, day.id, prat.id)
                    pratitioner["days"].append({day.id:{"date":day.date, "times": times}})
            
            pratictioners.append(PratitionerResponse(**pratitioner))
    
    return pratictioners

@route.put("/pratitioner/edit/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def edit_pratitioner(user_prat_data:EditPratitionerUserRequest, db:db_dependency, current_user:user_dependency, user_id:int = Path(ge=1)):
    prat_data = PratitionerRequest(image=user_prat_data.image,
                                    speciality=user_prat_data.speciality,
                                    office_number=user_prat_data.office_number,
                                    adress=user_prat_data.adress, language=user_prat_data.language,
                                    bio=user_prat_data.bio
                                    )
    user_data = EditUserRequest(names=user_prat_data.names, email=user_prat_data.email)
    try:
        prat = edit_prat(db, prat_data, user_id)
        user = edit_user(db, user_data, user_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    




                


