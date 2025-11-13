from db.connection import *
import pandas as pd
from db.models import session as db
from db.models import Robot,Telemetry
from pydantic import BaseModel, Field
df = pd.read_csv('robots.csv')
table_name = 'robots_table'
from sqlalchemy.orm import Session, joinedload
conn = get_postgres_connection()
from datetime import datetime

if conn is not None:
    try:
        df.to_sql('robots_table', conn, if_exists='fail', index=False)
        print("Table successfully written to database.")

    except Exception as e:
        print(f"Error writing to SQL: {e}")



async def health_check():
    """
    Handles GET requests to /api/health and returns a status JSON.
    """
    # Create the response dictionary
    response = {
        "status": "ok"
    }
    # Return the dictionary as a JSON response
    return response


async def robot_detail(status:str):
    robot_status = db.query(Robot).filter(Robot.status == status).all()
    return robot_status

async def robot_detail_id(id):
    # robot_data =db.query(Robot).filter(Robot.id == id).first()
    robot_data = db.query(Robot).options(
        joinedload(Robot.telemetry_records)
    ).filter(Robot.id == id).first()

    # --- Step 2: Extract the last 5 records from the loaded relationship ---
    # Since the relationship is defined with order_by="Telemetry.ts.desc()",
    # slicing [:5] gives you the 5 most recent records.
    if robot_data:
        last_5_telemetry = robot_data.telemetry_records[:5]

        # 3. Create the final response object
        if last_5_telemetry:
            response_data = {
                "robot_details": robot_data,
                "last_5_telemetry": last_5_telemetry
            }
        else:
            response_data = {
                "robot_details": robot_data,
                "last_5_telemetry": None
            }
    return response_data

class TelemetryInput(BaseModel):
    robot_id: str = Field(..., max_length=10)
    battery_pct: int = Field(..., ge=0, le=100)
    temp_c: float = Field(..., gt=0)
    latitude: float= Field(..., gt=0)
    longitude: float= Field(..., gt=0)
    ts: datetime

# async def

async def telementary_update(input_data:TelemetryInput,db):
    new_telemetry_entry = Telemetry(**input_data.model_dump())

    db.add(new_telemetry_entry)
    db.commit()
    db.refresh(new_telemetry_entry)

    return {
        "message": "Telemetry inserted!",
        "id": new_telemetry_entry.id
    }

async def robot_listing():
    robot_data =db.query(Robot).all()
    return robot_data


