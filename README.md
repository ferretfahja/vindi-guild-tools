# vindi-guild-crafting
Crafting and Gathering Discord bot for in house guild operations

## Prerequisites

- Python 3.12+
- MongoDB (local installation)
- Discord Bot Token

## Local Development Setup

### 1. MongoDB Setup

**Start the MongoDB server:**

```bash
# Start mongod (the MongoDB daemon)
mongod --dbpath /path/to/your/data/directory

# Or if using default data directory:
mongod
```

Keep this terminal open while developing. MongoDB runs on `localhost:27017` by default.

**Inspecting the database with mongosh:**

```bash
# Connect to the local MongoDB instance
mongosh

# Switch to the vindi database
use vindi

# View all collections
show collections

# View all users
db.users.find()

# View all crafting orders
db.crafting_orders.find()

# View all gathering orders
db.gathering_orders.find()

# Find a specific user
db.users.find({ name: "YourDiscordName" })

# Find open orders
db.crafting_orders.find({ status: "open" })

# Pretty print results
db.users.find().pretty()
```

### 2. Python Virtual Environment Setup

```bash
# Create a virtual environment
python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Configuration

Create a `.env` file in the project root (or edit the existing one):

```bash
VINDI_TOKEN=your_discord_bot_token_here
MONGO_URI=mongodb://localhost:27017/
```

### 4. Running the Bot

```bash
# Make sure venv is activated
source venv/bin/activate

# Run the bot
python main.py
```

You should see "MongoDB connected successfully!" if everything is configured correctly.

## Useful mongosh Commands

| Command | Description |
|---------|-------------|
| `show dbs` | List all databases |
| `use vindi` | Switch to vindi database |
| `show collections` | List all collections |
| `db.users.find()` | View all users |
| `db.users.countDocuments()` | Count total users |
| `db.crafting_orders.find({ status: "open" })` | Find open craft orders |
| `db.users.deleteMany({})` | Clear all users (careful!) |
| `db.dropDatabase()` | Delete entire database (careful!) |

## Project Structure

```
vindi-guild-crafting/
├── main.py                 # Discord bot entry point
├── db_actions/
│   ├── database.py         # MongoDB connection handling
│   ├── crafting_professions.py
│   ├── gathering_professions.py
│   ├── user_utils.py
│   └── guild_utils.py
├── models/                 # Data models
├── requirements.txt        # Python dependencies
├── DISCORD_COMMANDS.md     # Bot command documentation
└── .env                    # Environment variables (not committed)
```
