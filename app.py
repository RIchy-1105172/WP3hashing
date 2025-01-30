from flask import Flask, render_template, request

app = Flask(__name__, template_folder='app/templates')

@app.route('/')
def index():
    return render_template('beheerder_dashboard.html.jinja')

if __name__ == '__main__':
    app.run(debug=True)