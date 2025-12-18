import os
from src.common.db_client import DBClient, Config
from src.utils.logger import setup_logger

logger = setup_logger("task_create_table")

if __name__ == "__main__":
    client = DBClient(db_name=Config.TARGET_DB)
    sql_path = "schema/bus_trajectory_table.sql"
    
    try:
        if not os.path.exists(sql_path):
            raise FileNotFoundError(f"SQL file missing: {sql_path}")

        with open(sql_path, 'r') as f:
            sql_script = f.read()

        conn = client.get_connection()
        with conn.cursor() as cursor:
            cursor.execute(sql_script)
            logger.info(f"✅ Executed schema script: {sql_path}")
    except Exception as e:
        logger.error("Failed to create table", extra={"error": str(e)})