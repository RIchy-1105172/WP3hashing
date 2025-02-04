import sqlite3
from flask import Flask, render_template

app = Flask(__name__)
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

@app.route('/')
def index():
    return render_template('beheerder_dashboard.html.jinja')

@app.route('/dashboard')
def dashboard():
    # if check for admin or normal dashboard here
    return render_template('dashboard.html.jinja')

if __name__ == '__main__':
    app.run(debug=True)