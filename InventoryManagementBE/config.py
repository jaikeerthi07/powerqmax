import os
import pymysql
from datetime import timedelta

# 🔹 Make PyMySQL act like MySQLdb (Windows fix)
pymysql.install_as_MySQLdb()

IS_VERCEL = os.environ.get('VERCEL') == '1' or os.environ.get('VERCEL') == 'true'
USE_SQLITE = IS_VERCEL or os.environ.get('USE_SQLITE', '').lower() == 'true'

class Config:
    if os.environ.get('SQLALCHEMY_DATABASE_URI'):
        SQLALCHEMY_DATABASE_URI = os.environ.get('SQLALCHEMY_DATABASE_URI')
    elif USE_SQLITE:
        _db_path = '/tmp/powerqmax.db' if IS_VERCEL else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'powerqmax.db')
        SQLALCHEMY_DATABASE_URI = f'sqlite:///{_db_path}'
    else:
        SQLALCHEMY_DATABASE_URI = 'mysql://root:jaikeerthi07a@localhost/powerqmax'

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # File upload configuration
    UPLOAD_FOLDER = '/tmp/uploads' if IS_VERCEL else os.path.join(os.getcwd(), 'uploads')
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'pdf', 'docx', 'xlsx'}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # JWT Configuration
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'your-secret-key-change-this-in-production')
    JWT_TOKEN_LOCATION = ['headers']
    JWT_HEADER_NAME = 'Authorization'
    JWT_HEADER_TYPE = 'Bearer'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)