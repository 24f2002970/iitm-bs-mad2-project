import os
from dotenv import load_dotenv

load_dotenv()

class BaseConfig:
    DEBUG=False 
    SQL_ALCHEMY_TRACK_MODIFICATIONS= False 

class LocalDevlopmentConfig(BaseConfig):
    SQLALCHEMY_DATABASE_URI="sqlite:///database.sqlite3"
    DEBUG=True
    SECRET_KEY= os.environ.get("SECRET_KEY")
