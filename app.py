import sqlite3
from flask import Flask, g, render_template
from routes import main_routes, beheerder_routes, ervaringsdeskundige_routes
from database import close_connection

app = Flask(__name__)

app.teardown_appcontext(close_connection)

# adding routes
main_routes(app)
beheerder_routes(app)
ervaringsdeskundige_routes(app)

DATABASE = 'database.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(app, '_database', None)
    if db is not None:
        db.close()

@app.route('/dashboard')
def index():
    return render_template('beheerder_dashboard.html.jinja')

@app.route('/profile_list', methods=['GET', 'POST'])
def profile_list():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT voornaam, achternaam, postcode, emailadres, telefoonnummer, geboortedatum FROM ervaringsdeskundigen")
    ervaringsdeskundigen = cursor.fetchall()
    return render_template('profile_list.html', ervaringsdeskundigen=ervaringsdeskundigen)

@app.route('/personal_profile', methods=['GET', 'POST'])
def personal_profile():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM ervaringsdeskundigen")
    ervaringsdeskundigen = cursor.fetchall()
    return render_template('personal_profile.html', ervaringsdeskundigen=ervaringsdeskundigen)

@app.route('/')
def overview():
    return redirect('/login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    return render_template('loginpage.html')

if __name__ == '__main__':
    app.run(debug=True)