import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "change_this_secret_key")
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class DemoConfig(Config):
    SQLALCHEMY_DATABASE_URI = r"sqlite:///C:\Users\Administrator\Documents\charity_crm\instance\demo_charitycrm.db"
    DEBUG = True


class LiveConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///instance/charitycrm.db"
    )
    DEBUG = False
