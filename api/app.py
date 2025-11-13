from api import seed
from fastapi import APIRouter,HTTPException,status,Depends
from db.connection import *
from sqlalchemy.orm import Session # The synchronous Session
router = APIRouter()

@router.get('/health-check')
async def display_func():
    data =  await seed.health_check()
    return data

@router.get('/robot-status')
async def robot_status_listing(status_val:str):
    try:
        data = await seed.robot_detail(status_val)
        if data is None:
            # 3. If the resource is not found, raise an HTTPException with status code 404
            raise HTTPException(
                status_code=404,
                detail=f"Robot with status '{status_val}' not found."
            )
        return data
    except ValueError as e:
        # Handle the specific, expected failure (e.g., failed input validation)
        # This is a client-side mistake, so we return 400 Bad Request.
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e))
    except Exception as e:
        raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="An unexpected server error occurred."
            )

@router.get('/robot-data-by-id')
async def robot_status_listing(id:str):
    # try:
        data = await seed.robot_detail_id(id)
        return data
    # except ValueError as e:
    #     # Handle the specific, expected failure (e.g., failed input validation)
    #     # This is a client-side mistake, so we return 400 Bad Request.
    #     raise HTTPException(
    #         status_code=status.HTTP_400_BAD_REQUEST,
    #         detail=str(e))
    # except Exception as e:
    #     raise HTTPException(
    #         status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    #         detail="An unexpected server error occurred."
    #     )



@router.post('/add-telementary')
async def robot_status_listing(telemetry_input: seed.TelemetryInput, db: Session = Depends(get_db)):
    try:
        data = await seed.telementary_update(telemetry_input,db)
        return data
    except ValueError as e:
        # Handle the specific, expected failure (e.g., failed input validation)
        # This is a client-side mistake, so we return 400 Bad Request.
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected server error occurred."
        )

@router.get('/robot-listing')
async def robot_status_listing():
    try:
        data = await seed.robot_listing()
        return data
    except ValueError as e:
        # Handle the specific, expected failure (e.g., failed input validation)
        # This is a client-side mistake, so we return 400 Bad Request.
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected server error occurred."
        )
