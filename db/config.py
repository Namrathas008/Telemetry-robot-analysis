from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import json
import boto3

class Setting(BaseSettings):

    class Config:
        env_file=".env"

settings = Setting()