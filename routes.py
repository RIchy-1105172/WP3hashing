from database.db import get_db  # Import from db.py
from flask import render_template, request, redirect, url_for, flash, Blueprint, session, jsonify
from werkzeug.exceptions import abort
from queries import get_onderzoek_details, get_ervaringdeskundige_details, get_deelname_onderzoek_details

beheerder = Blueprint("beheerder", __name__, template_folder="templates", static_folder="static")

def main_routes(app):
    @app.route('/')
    def index():
        return "index"

#Weergeven van alle informatie gezamenlijk
@beheerder.route("/dashboard")
def dashboard():
    session['logged_in'] = True
    db = get_db()
    cursor = db.cursor()

    #everything from users/onderzoeken table
    ervaringsdeskundigen = cursor.execute("SELECT * FROM ervaringsdeskundigen").fetchall()
    onderzoeken = cursor.execute("SELECT * FROM onderzoeken").fetchall()
    deelname_onderzoek = cursor.execute("SELECT * FROM deelname_onderzoek").fetchall()

    deelname_with_details = []

    onderzoek_deelname = cursor.execute("SELECT * FROM deelname_onderzoek").fetchall()
    for deelnemer in onderzoek_deelname:
        deelname_dict = dict(deelnemer)
        deelname_with_details.append(deelnemer)

    onderzoeken_with_details = []
    #loop through all the onderzoeken
    #convert the onderzoek in a dict since you cannot update a row
    #Use the onderzoek id to get the correct beperking and type_beperking
    #If there is data "update" the dict otherwise "N/A"
    #Create new list with updated details
    for onderzoek in onderzoeken:
        onderzoek_dict = dict(onderzoek)
        onderzoek_details = get_onderzoek_details(cursor, onderzoek['id'])

        if onderzoek_details:
            onderzoek_dict.update({
                'beperking_naam': onderzoek_details.get('beperking_naam', 'N/A'),
                'beperking_beschrijving': onderzoek_details.get('beperking_beschrijving', 'N/A'),
                'type_beperking_naam': onderzoek_details.get('type_beperking_naam', 'N/A'),
                'type_beperking_beschrijving': onderzoek_details.get('type_beperking_beschrijving', 'N/A'),
                'organisatie_naam': onderzoek_details.get('organisatie_naam', 'N/A'),
                'organisatie_beschrijving': onderzoek_details.get('organisatie_beschrijving', 'N/A'),
                'status': onderzoek_details.get('status', 'N/A'),
                'status_beschrijving': onderzoek_details.get('status_beschrijving', 'N/A')
            })


            onderzoeken_with_details.append(onderzoek_dict)

    ervaringsdeskundige_with_details = []
    for ervaringsdeskundige in ervaringsdeskundigen:
        ervaringsdeskundige_dict = dict(ervaringsdeskundige)
        ervaringsdeskundige_details = get_ervaringdeskundige_details(cursor, ervaringsdeskundige['id'])
        if ervaringsdeskundige_details:
            ervaringsdeskundige_dict.update({
                'beperking_intensiteit': ervaringsdeskundige_details.get('beperking_intensiteit', 'N/A'),
                'beperking_naam': ervaringsdeskundige_details.get('beperking_naam', 'N/A'),
            })
        ervaringsdeskundige_with_details.append(ervaringsdeskundige_details)

    return render_template('beheerder_dashboard.html.jinja', ervaringsdeskundigen=ervaringsdeskundige_with_details, onderzoeken=onderzoeken_with_details, deelname=deelname_with_details)

#Weergeven van een lijst van alle beheerders
@beheerder.route("/overview")
def overview():
    if session.get('logged_in'):
        print(f'logged in')
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE is_mod == 1")
    users = cursor.fetchall()
    return render_template('beheerder_overview.html.jinja', users=users)

#Weergeven van een profiel van een gebruiker zowel, admin, mod of ervaringsdeskundige
@beheerder.route("/profile/<int:user_id>")
def profile(user_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM ervaringsdeskundigen WHERE id = ?", (user_id,))
    user_id = cursor.fetchone()
    return render_template('beheerder_profile.html.jinja', user=user_id)

#Weergeven van een lijst van alle onderzoeken
@beheerder.route("/onderzoek/overview")
def onderzoek_overview():
    return render_template('onderzoek_overview.html.jinja')

#Weergeven van details van een onderzoek
@beheerder.route("/onderzoek/<int:onderzoek_id>", methods=['GET', 'POST'])
def onderzoek(onderzoek_id):
    db = get_db()
    cursor = db.cursor()

    onderzoek_details = get_onderzoek_details(cursor, onderzoek_id)
    for key, value in onderzoek_details.items():
        print(key, value)

    return render_template('onderzoek_profile.html.jinja', onderzoek=onderzoek_details)

#weergeven van een lijst van alle ervaringsdeskundige
@beheerder.route("/ervaringsdeskundige/overview")
def ervaringsdeskundige_overview():
    return render_template('ervaringsdeskundige_overview.html.jinja')

#Nodig voor het veranderen van status van de onderzoek
@beheerder.route("/change_status/<int:onderzoek_id>", methods=['GET', 'POST'])
def change_status(onderzoek_id):
    new_status = request.json.get('status')
    print(f'new status: {new_status}')
    db = get_db()
    cursor = db.cursor()

    try:
        cursor.execute('UPDATE onderzoeken SET status_onderzoek_id = ? WHERE id = ?', (new_status, onderzoek_id))
        db.commit()
        return jsonify(success=True)
    except Exception as e:
        db.rollback()
        return jsonify(success=False, error=str(e))
    finally:
        cursor.close()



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


