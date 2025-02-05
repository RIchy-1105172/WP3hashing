from flask import render_template, request, redirect, url_for

def main_routes(app):
    @app.route('/')
    def index():
        return "index"


def beheerder_routes(app):
    @app.route("/beheerder")
    def home():
        return render_template('beheerder_dashboard.html.jinja')

def ervaringsdeskundige_routes(app):
    ...