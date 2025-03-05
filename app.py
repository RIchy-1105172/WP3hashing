import sqlite3
from routes import main_routes, beheerder, ervaringsdeskundige_routes
from database.db import close_connection
from flask import Flask, render_template, redirect, request, session, flash, g, jsonify
from werkzeug.security import check_password_hash

app = Flask(__name__)
DATABASE = 'database.db'
app.secret_key = '7bb04475b3aca681950ae2110d410890dd9df44dcdfe6083c316f283b0e3f1f9'

app.teardown_appcontext(close_connection)

# adding routes
main_routes(app)
app.register_blueprint(beheerder, url_prefix='/beheerder')
ervaringsdeskundige_routes(app)

DATABASE = 'database/database.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db


import sqlite3
from werkzeug.security import generate_password_hash

DATABASE = 'database.db'


def get_db():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db


def hash_passwords():
    db = get_db()

    users = db.execute('SELECT id, password FROM users').fetchall()

    for user in users:
        plain_password = user['password']

        hashed_password = generate_password_hash(plain_password)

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
def index():
    return render_template('beheerder_dashboard.html.jinja')
@app.route('/profile_list', methods=['GET', 'POST'])
def profielenlijst():
    return render_template('profile_list.html')

@app.route('/')
def overview():
    return redirect('/login')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['login']
        password = request.form['password']
        db = get_db()
        user = db.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({"success": True, "message": "Login successful!"})
            flash('Login successful!', 'success')
            return redirect('/dashboard')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({"success": False, "message": "Invalid email or password."})
            flash('Invalid email or password.', 'danger')
    return render_template('loginpage.html')


@app.route('/logout', methods=['GET', 'POST'])
def logout():
    return render_template('logoutpage.html')

if __name__ == '__main__':
    app.run(debug=True)
