from flask import Flask, render_template, redirect, request, session, flash, jsonify
from werkzeug.security import check_password_hash, generate_password_hash
from database.db import get_db, close_connection
from routes import main, beheerder, ervaringsdeskundige_routes
from config import Config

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

if __name__ == '__main__':
    app = create_app()
    app.run()


@app.route('/dashboard')
def dashboard():
    return render_template('beheerder_dashboard.html.jinja')


@app.route('/profile_list', methods=['GET', 'POST'])
def profile_list():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT voornaam, achternaam, postcode, email, telefoonnummer, geboortedatum FROM users")
    users = cursor.fetchall()
    return render_template('profile_list.html', users=users)


@app.route('/personal_profile', methods=['GET', 'POST'])
def personal_profile():
    db = get_db()
    cursor = db.cursor()
    user = cursor.execute("SELECT * FROM users WHERE id = ?", (1,)).fetchone()
    return render_template('personal_profile.html', user=user)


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
    session.pop('user_id', None)
    return render_template('logoutpage.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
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



def test_ajax_login():
    response = requests.post(f"{Config.BASE_URL}/login", headers={"X-Requested-With": "XMLHttpRequest"}, data={
        "login": "test@example.com",
        "password": "testpassword"
    })
    json_response = response.json()
    assert response.status_code == 200
    assert "success" in json_response
