
import os
from dotenv import load_dotenv

# Load environment variables from the project's .env file
load_dotenv()

# Read maximum upload size from environment
MAX_FILE_SIZE = int(
    os.getenv("MAX_FILE_SIZE", 10 * 1024 * 1024)
)
