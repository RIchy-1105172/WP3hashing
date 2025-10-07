from flask import render_template, request, redirect, url_for, flash, Blueprint, session, jsonify
from database.db import get_db
from queries import join_onderzoek_data, get_ervaringdeskundige_details, get_onderzoek_details, create_user, \
    get_onderzoek_status, get_status_name, get_locaties, get_deelname_onderzoek_details
from argon2 import PasswordHasher

beheerder = Blueprint("beheerder", __name__, template_folder="templates", static_folder="static")
main = Blueprint("ervaringdeskundige", __name__, template_folder="templates", static_folder="static")

@main.route('/')
def home():
    if 'username' in session:
        if session['is_mod']:
            return redirect(url_for('beheerder.dashboard'))
        else:
            return redirect(url_for('.user_dashboard'))
    else:
        return redirect(url_for('.login'))



@beheerder.route("/dashboard")
def dashboard():

    db = get_db()
    cursor = db.cursor()

    locaties = get_locaties(cursor)

    #everything from users/onderzoeken table
    ervaringsdeskundigen = cursor.execute("SELECT * FROM ervaringsdeskundigen").fetchall()
    deelname_onderzoek = cursor.execute("SELECT * FROM deelname_onderzoek").fetchall()

    deelname_with_details = []

    onderzoek_deelname = cursor.execute("SELECT * FROM deelname_onderzoek").fetchall()
    for deelnemer in onderzoek_deelname:
        deelname_dict = dict(deelnemer)
        deelname_with_details.append(deelnemer)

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

    onderzoeken_with_details = get_onderzoek_details(cursor)
    print(f'onderzoeken: {onderzoeken_with_details}')

    type_beperkingen = cursor.execute("SELECT * FROM type_beperking").fetchall()
    status_onderzoek = cursor.execute("SELECT * FROM status_onderzoek").fetchall()
    return render_template('beheerder_dashboard.html.jinja', session=session , status_onderzoek=status_onderzoek, type_beperkingen=type_beperkingen, ervaringsdeskundigen=ervaringsdeskundige_with_details, onderzoeken=onderzoeken_with_details, deelname=deelname_with_details, locaties=locaties)

@beheerder.route("/filter_onderzoeken", methods=['GET', 'POST'])
def filter_onderzoeken():
    db = get_db()
    cursor = db.cursor()

    filters = request.json
    filtered_onderzoeken = get_onderzoek_details(cursor, filters)

    return jsonify(filtered_onderzoeken)

#Weergeven van een lijst van alle beheerders
@beheerder.route("/overview", methods=['GET', 'POST'])
def overview():
    if session.get('logged_in'):
        print(f'logged in')

    if request.method=='POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        voornaam = request.form['voornaam']
        achternaam = request.form['achternaam']
        postcode = request.form['postcode']
        geslacht = request.form['geslacht']
        telefoonnummer = request.form['telefoonnummer']
        geboortedatum =request.form['geboortedatum']

        create_user(username, email, password, voornaam, achternaam, postcode, geslacht, telefoonnummer, geboortedatum)
        return redirect(url_for('beheerder.overview'))

    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE is_mod == 1")
    beheerders = cursor.fetchall()
    return render_template('beheerder_overview.html.jinja', beheerders=beheerders)

#Weergeven van een profiel van een gebruiker zowel, admin, mod of ervaringsdeskundige
@beheerder.route("profile/<int:user_id>")
def profile(user_id):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user_id = cursor.fetchone()
    return render_template('beheerder_profile.html.jinja', user=user_id)

@beheerder.route("/change_user", methods=['GET', 'POST'])
def change_user():
    data = request.get_json()
    user_id = data.get('id')
    column_type = data.get('column_type')
    new_input_value = data.get('input_value')

    conn = get_db()
    cursor = conn.cursor()

    query = f"update users set {column_type} = ? where id = ?"
    cursor.execute(query, (new_input_value, user_id))
    conn.commit()
    conn.close()

    if cursor.rowcount > 0:
        return jsonify({'message': f'Record {user_id} updated successfully'}), 200
    else:
        return jsonify({'message': 'Record not found'}), 404

#Weergeven van een lijst van alle onderzoeken
@beheerder.route("/onderzoek/overview", methods=['GET', 'POST'])
def onderzoek_overview():
    db = get_db()
    cursor = db.cursor()

    onderzoeken = get_onderzoek_details(cursor)


    return render_template('onderzoek_overview.html.jinja', onderzoeken=onderzoeken)

#Weergeven van details van een onderzoek
@beheerder.route("/onderzoek/<int:onderzoek_id>", methods=['GET', 'POST'])
def onderzoek(onderzoek_id):
    db = get_db()
    cursor = db.cursor()

    onderzoek_details = join_onderzoek_data(cursor, onderzoek_id)
    onderzoek_statussen = get_onderzoek_status(cursor)

    deelnames = get_deelname_onderzoek_details(cursor, onderzoek_id)
    if deelnames:
        for deelname in deelnames:
            print(f'deelname: {deelname}')
    else:
        deelnames = get_deelname_onderzoek_details(cursor, 1)
    return render_template('onderzoek_profile.html.jinja', deelnames=deelnames, onderzoek=onderzoek_details, statussen=onderzoek_statussen)

#weergeven van een lijst van alle ervaringsdeskundige
@beheerder.route("/ervaringsdeskundige/overview")
def ervaringsdeskundige_overview():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE is_mod == 0")
    ervaringdeskundigen = cursor.fetchall()
    return render_template('ervaringsdeskundige_overview.html.jinja', ervaringdeskundigen=ervaringdeskundigen)

@beheerder.route("/get_status", methods=['GET', 'POST'])
def get_status():
    db = get_db()
    cursor = db.cursor()

    data = request.get_json()
    status_id = data.get('status_id')

    status = get_status_name(cursor, status_id)

    return jsonify({'status_naam': status['name'], 'status_beschrijving': status['beschrijving']})

@beheerder.route("/make_admin", methods=['GET', 'POST'])
def make_admin():
    db = get_db()
    cursor = db.cursor()

    data = request.json
    user_id = data.get('user_id')

    cursor.execute("SELECT is_admin FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    if user['is_admin']:
        new_state = False
    else:
        new_state = True

    cursor.execute("UPDATE users SET is_admin = ? WHERE id = ?", (new_state, user_id))
    db.commit()

    return jsonify(f"Updated {user_id} to {new_state}")


@beheerder.route('/get_user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT is_admin FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    if user:
        return jsonify({"is_admin": user['is_admin']})
    else:
        return jsonify({"error": "User not found"}), 404

#Nodig voor het veranderen van status van de onderzoek
@beheerder.route("/update_status/<int:onderzoek_id>", methods=['GET', 'POST'])
def update_status(onderzoek_id):
    new_status = request.json.get('status')
    object_type = request.json.get('object_type')
    print(f'new status: {new_status}')
    db = get_db()
    cursor = db.cursor()

    print(f'id: {onderzoek_id}')
    try:
        print(f'type: {object_type}')
        if object_type == "onderzoek":
            cursor.execute('UPDATE onderzoeken SET status_onderzoek_id = ? WHERE id = ?', (new_status, onderzoek_id))
        elif object_type == "ervaringsdeskundige":
            cursor.execute('UPDATE users SET user_status = ? WHERE id = ?', (new_status, onderzoek_id))
        elif object_type == "deelname":
            cursor.execute('UPDATE deelname_onderzoek SET deelname_status = ? WHERE deelname_id = ?', (new_status, onderzoek_id))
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


@main.route('/profile_list', methods=['GET', 'POST'])
def profile_list():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT voornaam, achternaam, postcode, email, telefoonnummer, geboortedatum FROM users")
    users = cursor.fetchall()
    return render_template('profile_list.html', users=users)

@main.route('/personal_profile', methods=['GET', 'POST'])
def personal_profile():
    db = get_db()
    cursor = db.cursor()
    user = cursor.execute("SELECT * FROM users WHERE id = ?", (1,)).fetchone()
    return render_template('personal_profile.html', user=user)

@main.route('/')
def overview():
    return redirect('/login')


@main.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = (request.form.get('login') or request.form.get('email') or '').strip().lower()
        pw = request.form.get('password') or ''
        db = get_db()
        try:
            u = db.execute('SELECT id,email,password_hash,password FROM users WHERE email=?', (email,)).fetchone()
        except Exception as e:
            print('db err', e); u=None
        ok = False
        if u:
            try:
                if u['password_hash']:
                    try:
                        ph.verify(u['password_hash'], pw)
                        ok = True
                        try:
                            if ph.check_needs_rehash(u['password_hash']):
                                nh = ph.hash(pw)
                                db.execute('UPDATE users SET password_hash=? WHERE id=?', (nh, u['id'])); db.commit()
                        except Exception as e:
                            print('rehash?', e)
                    except Exception:
                        ok = False
                elif u['password'] is not None:
                    if u['password'] == pw:
                        ok = True
                        try:
                            nh = ph.hash(pw)
                            db.execute('UPDATE users SET password_hash=?, password=NULL WHERE id=?', (nh, u['id']))
                            db.commit()
                        except Exception as e:
                            print('migrate fail', e)
            except Exception as e:
                print('verify fail', e); ok=False
        if ok:
            session['user_id'] = u['id']
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({"success": True, "message": "Login successful!"})
            flash('Login successful!', 'success')
            return redirect('/dashboard')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({"success": False, "message": "Invalid email or password."})
            flash('Invalid email or password.', 'danger')
    return render_template('loginpage.html')

@main.route('/logout', methods=['GET', 'POST'])
def logout():
    session.pop('user_id', None)
    return render_template('logoutpage.html')


@main.route('/register', methods=['GET', 'POST'])
def register():
    return render_template('registerpage.html')


@main.route('/user_dashboard')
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

