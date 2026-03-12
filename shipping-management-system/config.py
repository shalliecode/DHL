import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY')
    
    # Database configuration - Using SQLite for Windows development
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_recycle': 280,
        'pool_pre_ping': True,
    }
    
    GOOGLE_MAPS_API_KEY = os.environ.get('GOOGLE_MAPS_API_KEY') or ''
    
    # Mail configuration
    MAIL_SERVER = os.environ.get('MAIL_SERVER') or 'smtp.gmail.com'
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or 587)
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS') or True
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    
    # Application settings
    PACKAGE_CODE_LENGTH = 20
    DEFAULT_TIMEZONE = 'UTC'
    BASE_URL = os.environ.get('BASE_URL')
    
    # Rate calculation constants
    BASE_RATES = {
        'air': {'express': 15.0, 'standard': 10.0, 'freight': 8.0},
        'ground': {'express': 8.0, 'standard': 5.0, 'freight': 3.0},
        'sea': {'express': 5.0, 'standard': 3.0, 'freight': 1.5}
    }
    
    # Weight multipliers
    WEIGHT_RATES = {
        'documents': 1.0,
        'electronics': 2.5,
        'fragile': 2.0,
        'general': 1.5
    }