import os

from dotenv import load_dotenv


class Settings:
    def __init__(self):
        load_dotenv()
        self.PG_HOST = os.getenv("PG_HOST")
        self.PG_PORT = int(os.getenv("PG_PORT"))
        self.PG_DATABASE = os.getenv("PG_DATABASE")
        self.PG_USERNAME = os.getenv("PG_USERNAME")
        self.PG_PASSWORD = os.getenv("PG_PASSWORD")


env_settings = Settings()
