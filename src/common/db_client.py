import os
import time
import pymysql
from dotenv import load_dotenv
from src.utils.logger import setup_logger

load_dotenv() # Load .env file

logger = setup_logger("db_client")

class Config:
    HOST = os.getenv("DB_HOST")
    USER = os.getenv("DB_USER")
    PASSWORD = os.getenv("DB_PASSWORD")
    PORT = int(os.getenv("DB_PORT", 3306))
    TARGET_DB = os.getenv("TARGET_DB_NAME")

class DBClient:
    def __init__(self, db_name=None):
        self.db_name = db_name  

    def get_connection(self):
        retries = 5
        while retries > 0:
            try:
                conn = pymysql.connect(
                    host=Config.HOST,
                    user=Config.USER,
                    password=Config.PASSWORD,
                    database=self.db_name,
                    port=Config.PORT,
                    cursorclass=pymysql.cursors.DictCursor,
                    autocommit=True
                )
                return conn
            except pymysql.MySQLError as e:
                logger.warning(f"Connection failed. Retrying... ({retries} left)", extra={"error": str(e)})
                time.sleep(2)
                retries -= 1
        
        logger.error("❌ Could not connect to Database Service.")
        raise ConnectionError("DB Unreachable")