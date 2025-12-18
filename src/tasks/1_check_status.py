from src.common.db_client import DBClient, Config
from src.utils.logger import setup_logger

logger = setup_logger("task_check_status")

if __name__ == "__main__":
    client = DBClient(db_name=Config.TARGET_DB)
    try:
        conn = client.get_connection()
        with conn.cursor() as cursor:
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            logger.info(f"✅ Connected to {Config.TARGET_DB}", extra={"table_count": len(tables)})
            
            for table in tables:
                t_name = list(table.values())[0]
                cursor.execute(f"SELECT COUNT(*) as c FROM {t_name}")
                count = cursor.fetchone()['c']
                print(f" - Table: {t_name} | Rows: {count}")
    except Exception as e:
        logger.error("Check status failed", extra={"error": str(e)})