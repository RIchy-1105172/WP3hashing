import sqlite3
from flask import Flask, g, render_template
from routes import beheerder, ervaringsdeskundige_routes
from api import api
from database.db import close_connection
from flask import Flask, render_template, redirect, request, session, flash, g, jsonify, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from flask_cors import CORS

app = Flask(__name__)

app.teardown_appcontext(close_connection)

# adding routes
ervaringsdeskundige_routes(app)

app.secret_key = '7bb04475b3aca681950ae2110d410890dd9df44dcdfe6083c316f283b0e3f1f9'

app.teardown_appcontext(close_connection)

# adding routes
app.register_blueprint(beheerder, url_prefix='/beheerder')

CORS(api)
app.register_blueprint(api, url_prefix='/api')

DATABASE = 'database/database.db'

# def get_db():
#     db = getattr(g, '_database', None)
#     if db is None:
#         db = g._database = sqlite3.connect(DATABASE)
#         db.row_factory = sqlite3.Row
#     return db

app.secret_key = 'WP3'

@app.route('/')
def home():
    if 'username' in session:
        return f"Welcome {session['username']}"
    return "You are not logged in. <a href='/login'>Login to your account</a>"

def get_db():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db

def hash_passwords():
    db = get_db()

    users = db.execute('SELECT id, password FROM users').fetchall()

    for user in users:
        plain_password = user['password']

        if not plain_password.startswith("pbkdf2:"):
            hashed_password = generate_password_hash(plain_password, method='pbkdf2:sha256')
            db.execute('UPDATE users SET password = ? WHERE id = ?', (hashed_password, user['id']))

    db.commit()
    print("Passwords updated successfully.")

if __name__ == '__main__':
    hash_passwords()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(app, '_database', None)
    if db is not None:
        db.close()

@app.route('/dashboard')
def dashboard():
    return render_template('beheerder_dashboard.html.jinja')

@app.route('/profile_list', methods=['GET', 'POST'])
def profile_list():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT voornaam, achternaam, postcode, email, telefoonnummer, geboortedatum FROM users")
    users = cursor.fetchall()
    return render_template('profile_list.html',users=users)

@app.route('/personal_profile', methods=['GET', 'POST'])
def personal_profile():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    return render_template('personal_profile.html', users=users)

@app.route('/')
def overview():
    return redirect('/login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        db = get_db()
        user = db.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['email'] = user['email']
            session['logged_in'] = True
            return jsonify({'success': True, 'message': 'Login succesvol!'})
        else:
            return jsonify({'success': False, 'message': 'Ongeldige emailadres of wachtwoord.'})
    print(session)
    return render_template('loginpage.html')


@app.route('/logout', methods=['GET', 'POST'])
def logout():
    session.pop('user_id', None)
    return render_template('logoutpage.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        voornaam = request.form.get('voornaam')
        achternaam = request.form.get('achternaam')
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        db = get_db()
        cursor = db.cursor()

        cursor.execute("""INSERT INTO users (voornaam, achternaam, username, email, password) VALUES (?, ?, ?, ?, ?)""", (voornaam, achternaam, username, email, password))
        db.commit()
        return jsonify({"success": True, "message": "Registratie succesvol!"})

    return render_template('registerpage.html')

@app.route('/user_dashboard')
def user_dashboard():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT * FROM onderzoeken
    """)
    onderzoeken = [dict(row) for row in cursor.fetchall()]

    cursor.execute("""
        SELECT id, naam FROM organisaties
    """)
    organisaties = dict(cursor.fetchall())

    for onderzoek in onderzoeken:
        onderzoek['organisatie_naam'] = organisaties.get(onderzoek['organisatie_id'], "Onbekend")

    return render_template('dashboard.html.jinja', onderzoeken=onderzoeken)

if __name__ == "__main__":
    app.run(debug=True)

import requests

BASE_URL = "http://127.0.0.1:5000"

def test_ajax_login():
    response = requests.post(f"{BASE_URL}/login", headers={"X-Requested-With": "XMLHttpRequest"}, data={
        "login": "test@example.com",
        "password": "testpassword"
    })
    json_response = response.json()
    assert response.status_code == 200
    assert "success" in json_response
