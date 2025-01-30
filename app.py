from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('beheerder_dashboard.html.jinja')

if __name__ == '__main__':
    app.run(debug=True)