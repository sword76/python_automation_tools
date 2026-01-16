# NOTE: Create a file named '.env' in the same directory as this script
# with content like:
# API_KEY=your_secret_token_here
# DB_URL=postgresql://user:password@localhost/db

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

api_key = os.getenv("API_KEY")
db_url = os.getenv("DB_URL")

if api_key:
    print(f"API_KEY loaded: {api_key[:4]}...")
else:
    print("API_KEY not found in .env or environment variables.")

if db_url:
    print(f"DB_URL loaded: { {db_url} }")
else:
    print("DB_URL not found in .env or environment variables.")
