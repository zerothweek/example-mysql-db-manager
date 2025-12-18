from src.common.db_client import DBClient, Config
from src.utils.logger import setup_logger

logger = setup_logger("task_create_db")

if __name__ == "__main__":
    client = DBClient(db_name=None) # Connect to server root
    try:
        conn = client.get_connection()
        with conn.cursor() as cursor:
            logger.info(f"Creating database: {Config.TARGET_DB}")
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.TARGET_DB}")
            logger.info("✅ Database created or already exists.")
    except Exception as e:
        logger.error("Failed to create DB", extra={"error": str(e)})