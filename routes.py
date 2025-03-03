from database.db import get_db  # Import from db.py
from flask import render_template, request, redirect, url_for, flash, Blueprint
from werkzeug.exceptions import abort

beheerder = Blueprint("beheerder", __name__, template_folder="templates", static_folder="static")

def main_routes(app):
    @app.route('/')
    def index():
        return "index"

@beheerder.route("/dashboard")
def dashboard():
    db = get_db()
    cursor = db.cursor()
    ervaringsdeskundigen = cursor.execute("SELECT * FROM users WHERE is_mod = 0").fetchall()
    onderzoeken = cursor.execute("SELECT * FROM onderzoeken").fetchall()
    return render_template('beheerder_dashboard.html.jinja', ervaringsdeskundigen=ervaringsdeskundigen, onderzoeken=onderzoeken)

@beheerder.route("/overview")
def overview():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM ervaringsdeskundigen")
    ervaringsdeskundigen = cursor.fetchall()
    return render_template('beheerder_overview.html.jinja', ervaringsdeskundigen = ervaringsdeskundigen)

@beheerder.route("/profile/<int:user_id>")
def profile(user_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM ervaringsdeskundigen WHERE id = ?", (user_id,))
    user_id = cursor.fetchone()
    return render_template('beheerder_profile.html.jinja', user=user_id)

def ervaringsdeskundige_routes(app):
    @app.route('/ervaringsdeskundige', methods=['GET', 'POST'])
    def ervaringsdeskundige():
        db = get_db()

        if request.method == 'POST':
            # Get form data
            voornaam = request.form.get('voornaam')
            achternaam = request.form.get('achternaam')
            postcode = request.form.get('postcode')
            geslacht = request.form.get('geslacht')
            emailadres = request.form.get('emailadres')
            telefoonnummer = request.form.get('telefoonnummer')
            geboortedatum = request.form.get('geboortedatum')
            type_beperking = request.form.get('type_beperking')
            gebruikte_hulpmiddelen = request.form.get('gebruikte_hulpmiddelen')
            kort_voorstellen = request.form.get('kort_voorstellen')
            bijzonderheden = request.form.get('bijzonderheden')
            akkoord_met_voorwaarden = request.form.get('akkoord_met_voorwaarden', False)
            toezichthouder = request.form.get('toezichthouder', False)
            naam_voogd_of_toezichthouder = request.form.get('naam_voogd_of_toezichthouder')
            emailadres_voogd_of_toezichthouder = request.form.get('emailadres_voogd_of_toezichthouder')
            telefoonnummer_voogd_of_toezichthouder = request.form.get('telefoonnummer_voogd_of_toezichthouder')
            voorkeur_benadering = request.form.get('voorkeur_benadering')
            type_onderzoek = request.form.get('type_onderzoek')
            bijzonderheden_beschikbaarheid = request.form.get('bijzonderheden_beschikbaarheid')

            # Validation and saving to database
            if not voornaam or not emailadres:
                flash("Voornaam and Emailadres are required!", "error")
            else:
                try:
                    db.execute('''
                        INSERT INTO ervaringsdeskundigen (
                            voornaam, achternaam, postcode, geslacht, emailadres,
                            telefoonnummer, geboortedatum, type_beperking,
                            gebruikte_hulpmiddelen, kort_voorstellen, bijzonderheden,
                            akkoord_met_voorwaarden, toezichthouder,
                            naam_voogd_of_toezichthouder, emailadres_voogd_of_toezichthouder,
                            telefoonnummer_voogd_of_toezichthouder, voorkeur_benadering,
                            type_onderzoek, bijzonderheden_beschikbaarheid
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        voornaam, achternaam, postcode, geslacht, emailadres,
                        telefoonnummer, geboortedatum, type_beperking,
                        gebruikte_hulpmiddelen, kort_voorstellen, bijzonderheden,
                        akkoord_met_voorwaarden, toezichthouder,
                        naam_voogd_of_toezichthouder, emailadres_voogd_of_toezichthouder,
                        telefoonnummer_voogd_of_toezichthouder, voorkeur_benadering,
                        type_onderzoek, bijzonderheden_beschikbaarheid
                    ))
                    db.commit()
                    flash("Ervaringsdeskundige successfully saved!", "success")
                    return redirect(url_for('ervaringsdeskundige'))
                except Exception as e:
                    flash(f"Error saving data: {e}", "error")

        return render_template('ervaringsdeskundige.html')

def onderzoek(app):

    @app.route("onderzoek", methods=['GET', 'POST'])
    def onderzoek():
        return render_template('onderzoek.html.jinja')


