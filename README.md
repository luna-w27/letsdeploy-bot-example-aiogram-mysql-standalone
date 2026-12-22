# Telegram Bot Example with Aiogram and MySQL

Simple example of a Telegram bot built with **aiogram 3.x** and **MySQL** database.

## Features

- User registration and tracking
- User statistics
- Counter functionality
- MySQL database integration
- Asynchronous database operations with aiomysql

## Project Structure

```
example-aiogram-mysql/
├── bot.py              # Main bot file with handlers
├── database.py         # Database operations
├── config.py           # Configuration management
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
└── README.md          # This file
```

## Requirements

- Python 3.9 or higher
- MySQL 8.0 or higher
- Telegram Bot Token (get it from [@BotFather](https://t.me/BotFather))

## Installation

### 1. Clone the repository

```bash
git clone git@github.com:letsdeploy-bot/example-aiogram-mysql.git
cd example-aiogram-mysql
```

### 2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

```bash
cp .env.example .env
```

Edit `.env` file and add your bot token:

```env
BOT_TOKEN=your_bot_token_from_botfather
```

### 5. Set up MySQL database

Create a database and user:

```sql
CREATE DATABASE telegram_bot;
CREATE USER 'bot_user'@'localhost' IDENTIFIED BY 'bot_password';
GRANT ALL PRIVILEGES ON telegram_bot.* TO 'bot_user'@'localhost';
FLUSH PRIVILEGES;
```

Update `.env` with your MySQL credentials if different from defaults.

### 6. Run the bot

```bash
python bot.py
```

## Available Commands

- `/start` - Start the bot and register user
- `/stats` - Show user statistics
- `/count` - Increment your counter

## Database Schema

### users table

| Column     | Type         | Description                |
|------------|--------------|----------------------------|
| id         | INT          | Primary key (auto-increment) |
| user_id    | BIGINT       | Telegram user ID (unique)  |
| username   | VARCHAR(255) | Telegram username          |
| counter    | INT          | User's counter value       |
| created_at | TIMESTAMP    | Registration timestamp     |
| updated_at | TIMESTAMP    | Last update timestamp      |

## Development

### Project uses:

- **aiogram 3.14.0** - Modern async Telegram Bot framework
- **aiomysql 0.2.0** - Async MySQL driver
- **python-dotenv 1.0.1** - Environment variables management

### Code structure:

- `bot.py` - Bot handlers and main application logic
- `database.py` - Database class with async methods
- `config.py` - Configuration loading from environment variables

## Troubleshooting

### Connection Error

If you get a database connection error, make sure:
- MySQL is running
- Credentials in `.env` are correct
- Database exists
- User has proper permissions

### Bot Not Responding

- Check if `BOT_TOKEN` in `.env` is correct
- Make sure bot is not running elsewhere
- Check logs for errors

## License

MIT

## Contributing

Pull requests are welcome! For major changes, please open an issue first.
