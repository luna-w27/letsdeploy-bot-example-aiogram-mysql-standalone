"""
Database module for MySQL operations using aiomysql
"""
import aiomysql
import logging
from typing import Optional, Dict
from config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME

logger = logging.getLogger(__name__)


class Database:
    def __init__(self):
        self.pool: Optional[aiomysql.Pool] = None

    async def connect(self):
        """Create connection pool to MySQL database"""
        try:
            self.pool = await aiomysql.create_pool(
                host=DB_HOST,
                port=DB_PORT,
                user=DB_USER,
                password=DB_PASSWORD,
                db=DB_NAME,
                autocommit=True,
                minsize=1,
                maxsize=10
            )
            logger.info(f"Connected to MySQL database: {DB_NAME}")
        except Exception as e:
            logger.error(f"Error connecting to database: {e}")
            raise

    async def close(self):
        """Close database connection pool"""
        if self.pool:
            self.pool.close()
            await self.pool.wait_closed()
            logger.info("Database connection closed")

    async def create_tables(self):
        """Create necessary tables if they don't exist"""
        create_users_table = """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id BIGINT UNIQUE NOT NULL,
            username VARCHAR(255),
            counter INT DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            INDEX idx_user_id (user_id)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
        """

        async with self.pool.acquire() as conn:
            async with conn.cursor() as cursor:
                await cursor.execute(create_users_table)
                logger.info("Database tables created/verified")

    async def add_user(self, user_id: int, username: str) -> bool:
        """Add or update user in database"""
        query = """
        INSERT INTO users (user_id, username)
        VALUES (%s, %s)
        ON DUPLICATE KEY UPDATE username = %s
        """
        try:
            async with self.pool.acquire() as conn:
                async with conn.cursor() as cursor:
                    await cursor.execute(query, (user_id, username, username))
                    return True
        except Exception as e:
            logger.error(f"Error adding user {user_id}: {e}")
            return False

    async def get_user(self, user_id: int) -> Optional[Dict]:
        """Get user data from database"""
        query = "SELECT user_id, username, counter, created_at FROM users WHERE user_id = %s"
        try:
            async with self.pool.acquire() as conn:
                async with conn.cursor(aiomysql.DictCursor) as cursor:
                    await cursor.execute(query, (user_id,))
                    result = await cursor.fetchone()
                    return result
        except Exception as e:
            logger.error(f"Error getting user {user_id}: {e}")
            return None

    async def increment_counter(self, user_id: int) -> Optional[int]:
        """Increment user counter and return new value"""
        query = "UPDATE users SET counter = counter + 1 WHERE user_id = %s"
        select_query = "SELECT counter FROM users WHERE user_id = %s"
        try:
            async with self.pool.acquire() as conn:
                async with conn.cursor() as cursor:
                    await cursor.execute(query, (user_id,))
                    if cursor.rowcount > 0:
                        await cursor.execute(select_query, (user_id,))
                        result = await cursor.fetchone()
                        return result[0] if result else None
                    return None
        except Exception as e:
            logger.error(f"Error incrementing counter for user {user_id}: {e}")
            return None

    async def get_total_users(self) -> int:
        """Get total number of users"""
        query = "SELECT COUNT(*) FROM users"
        try:
            async with self.pool.acquire() as conn:
                async with conn.cursor() as cursor:
                    await cursor.execute(query)
                    result = await cursor.fetchone()
                    return result[0] if result else 0
        except Exception as e:
            logger.error(f"Error getting total users: {e}")
            return 0
