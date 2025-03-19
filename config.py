import os


class Config:
    DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'database', 'database.db')
    SECRET_KEY = os.environ.get('5cy16475b3aca681950ae2110d410890dd9df44dcdfe6083c316f283b0e3f1f9','7bb04475b3aca681950ae2110d410890dd9df44dcdfe6083c316f283b0e3f1f9')
    BASE_URL = "http://127.0.0.1:5000"
