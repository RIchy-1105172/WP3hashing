import sqlite3
from flask import Flask, render_template, redirect, g
from routes import main_routes, beheerder, ervaringsdeskundige_routes
from database.db import close_connection

app = Flask(__name__)
DATABASE = 'database.db'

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
    return render_template('loginpage.html')

@app.route('/logout', methods=['GET', 'POST'])
def logout():
    return render_template('logoutpage.html')

if __name__ == '__main__':
    app.run(debug=True)
