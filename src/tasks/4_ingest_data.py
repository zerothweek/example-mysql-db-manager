import asyncio
import aiomysql
import json
import random
from src.common.db_client import Config
from src.utils.logger import setup_logger

logger = setup_logger("task_ingest_data")

async def mock_api_call():
    """Simulates fetching data from an external API"""
    await asyncio.sleep(0.5) 
    return {"user": f"user_{random.randint(1, 100)}", "value": random.random()}

async def save_to_db(pool, data):
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            sql = "INSERT INTO users (username, data_payload) VALUES (%s, %s)"
            await cur.execute(sql, (data['user'], json.dumps(data)))
            await conn.commit()
            logger.info("Data saved", extra={"user": data['user']})

async def run_pipeline():
    # Async Pool Creation
    pool = await aiomysql.create_pool(
        host=Config.HOST, port=Config.PORT,
        user=Config.USER, password=Config.PASSWORD, 
        db=Config.TARGET_DB, minsize=1, maxsize=5
    )

    logger.info("🚀 Starting Async Ingestion Pipeline...")
    try:
        tasks = []
        for _ in range(5): # Simulate 5 concurrent incoming requests
            data = await mock_api_call()
            task = asyncio.create_task(save_to_db(pool, data))
            tasks.append(task)
        
        await asyncio.gather(*tasks)
        logger.info("✅ All tasks completed.")
    finally:
        pool.close()
        await pool.wait_closed()

if __name__ == "__main__":
    asyncio.run(run_pipeline())