"""
Simple Telegram bot example using aiogram 3.x and MySQL
"""
import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from database import Database
from config import BOT_TOKEN

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize bot and dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
db = Database()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    """Handle /start command"""
    user_id = message.from_user.id
    username = message.from_user.username or "Unknown"

    # Save user to database
    await db.add_user(user_id, username)

    await message.answer(
        f"Hello, {message.from_user.first_name}!\n\n"
        f"Available commands:\n"
        f"/start - Start the bot\n"
        f"/stats - Show user statistics\n"
        f"/count - Increment your counter"
    )


@dp.message(Command("stats"))
async def cmd_stats(message: Message):
    """Show user statistics"""
    user_id = message.from_user.id
    user_data = await db.get_user(user_id)

    if user_data:
        total_users = await db.get_total_users()
        await message.answer(
            f"Your stats:\n"
            f"User ID: {user_data['user_id']}\n"
            f"Username: {user_data['username']}\n"
            f"Counter: {user_data['counter']}\n"
            f"Registered: {user_data['created_at']}\n\n"
            f"Total users: {total_users}"
        )
    else:
        await message.answer("User not found. Please use /start first.")


@dp.message(Command("count"))
async def cmd_count(message: Message):
    """Increment user counter"""
    user_id = message.from_user.id
    new_count = await db.increment_counter(user_id)

    if new_count is not None:
        await message.answer(f"Your counter: {new_count}")
    else:
        await message.answer("Error updating counter. Please use /start first.")


@dp.message(F.text)
async def echo_message(message: Message):
    """Echo all text messages"""
    await message.answer(f"You said: {message.text}")


async def on_startup():
    """Initialize database on startup"""
    await db.connect()
    await db.create_tables()
    logger.info("Bot started successfully!")


async def on_shutdown():
    """Close database connection on shutdown"""
    await db.close()
    logger.info("Bot stopped.")


async def main():
    """Main function to run the bot"""
    await on_startup()
    try:
        await dp.start_polling(bot)
    finally:
        await on_shutdown()


if __name__ == "__main__":
    asyncio.run(main())
