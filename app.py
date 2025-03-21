from flask import Flask, render_template, redirect, request, session, flash, jsonify
from werkzeug.security import check_password_hash, generate_password_hash
from database.db import get_db, close_connection
from routes import main, beheerder, ervaringsdeskundige_routes
from config import Config
import requests

def create_app(config=Config):
    app = Flask(__name__)
    app.config.from_object(config)

    @app.teardown_appcontext
    def close_db_connection(exception):
        close_connection()

    app.register_blueprint(main, url_prefix='/')
    app.register_blueprint(beheerder, url_prefix='/beheerder')
    ervaringsdeskundige_routes(app)

    return app

def hash_passwords():
    db = get_db()

    users = db.execute('SELECT id, password FROM users').fetchall()

    for user in users:
        plain_password = user['password']

        if not plain_password.startswith("pbkdf2:"):
            hashed_password = generate_password_hash(plain_password, method='pbkdf2:sha256')
            db.execute('UPDATE users SET password = ? WHERE id = ?', (hashed_password, user['id']))

    return app

if __name__ == '__main__':
    app = create_app()
    app.run()

def test_ajax_login():
    response = requests.post(f"{Config.BASE_URL}/login", headers={"X-Requested-With": "XMLHttpRequest"}, data={
        "login": "test@example.com",
        "password": "testpassword"
    })
    json_response = response.json()
    assert response.status_code == 200
    assert "success" in json_response