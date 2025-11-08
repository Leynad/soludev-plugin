import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SOLUDEV_BASE_URL = os.getenv('SOLUDEV_BASE_URL', 'http://localhost:8080')
    SOLUDEV_USERNAME = os.getenv('SOLUDEV_USERNAME', 'admin')
    SOLUDEV_API_KEY = os.getenv('SOLUDEV_API_KEY', '')
    ANECDOTES_API_TOKEN = os.getenv('ANECDOTES_API_TOKEN', '')
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = 'logs/plugin.log'
    REQUEST_TIMEOUT = 30
    
    @staticmethod
    def validate():
        if not Config.SOLUDEV_API_KEY:
            raise ValueError("SOLUDEV_API_KEY is required")
        if not Config.ANECDOTES_API_TOKEN:
            raise ValueError("ANECDOTES_API_TOKEN is required")
