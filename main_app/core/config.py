import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    """
    Application configuration settings class
    """

    APP_NAME: str = os.getenv("APP_NAME", "TestWork12")
    """Application name"""

    DB_NAME: str = os.getenv("DB_NAME", "dev")
    """MongoDB database name"""

    DB_USER: str = os.getenv("DB_USER", "dev")
    """MongoDB username"""

    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "dev")
    """MongoDB password"""

    DB_HOST: str = os.getenv("DB_HOST", "mongodb")
    """MongoDB host address"""

    DB_PORT: str = os.getenv("DB_PORT", "27017")
    """MongoDB port number"""

    REDIS_HOST: str = os.getenv("REDIS_HOST", "redis")
    """Redis host address"""

    REDIS_PORT: str = os.getenv("REDIS_PORT", "6379")
    """Redis port number"""

    PARSE_URL: str = os.getenv("PARSE_URL", "https://quotes.toscrape.com/")
    """URL for data parsing"""

    @property
    def DB_URL(self) -> str:
        """
        Generates MongoDB connection URL

        :return: Full MongoDB connection string
        """
        return f"mongodb://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}"

    @property
    def CELERY_BROKER_URL(self) -> str:
        """
        Generates Celery broker URL

        :return: Redis connection string for Celery
        """
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}"


settings = Settings()
"""Global settings instance"""
