import json
import os
from database.db import init_db
from flask import Flask
from database.db import get_db
from werkzeug.security import generate_password_hash, check_password_hash

print(os.path.abspath(os.path.dirname(__file__)))
basedir = os.path.abspath(os.path.dirname(__file__))
print(basedir)

def get_json_path(filename):
    return os.path.join(basedir, 'json', filename)

users_json = get_json_path('users.json')
type_beperking_json = get_json_path('type_beperking.json')
intensiteit_beperking_json = get_json_path('intensiteit_beperking.json')
beperking_json = get_json_path('beperking.json')
ervaringsdeskundige_json = get_json_path('ervaringsdeskundigen.json')
ervaringsdeskundige_beperking_json = get_json_path('ervaringsdeskundige_beperking.json')
status_onderzoek_json = get_json_path('status_onderzoek.json')
type_onderzoek_json = get_json_path('type_onderzoek.json')
onderzoek_json = get_json_path('onderzoeken.json')
organisatie_json = get_json_path('organisaties.json')
contactpersoon_json = get_json_path('contactpersonen.json')
deelname_onderzoek_json = get_json_path('deelname_onderzoek.json')
contactpersoon_organisatie_json = get_json_path('contactpersoon_organisatie.json')
locaties_json = get_json_path('locaties.json')  # Added locaties json path

def load_data_json(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data

def insert_users():
    data = load_data_json(users_json)
    query = '''
        INSERT INTO users (username, email, password, voornaam, achternaam, postcode, geslacht, telefoonnummer, geboortedatum, user_status, is_mod, is_admin)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
    '''
    for user in data:
        cursor.execute(query, (
            user['username'], user['email'], user['password'], user['voornaam'],
            user['achternaam'], user['postcode'], user['geslacht'],
            user['telefoonnummer'], user['geboortedatum'],user['user_status'], user['is_mod'], user['is_admin']))

def insert_type_beperking():
    data = load_data_json(type_beperking_json)
    query = '''
        INSERT INTO type_beperking (name, description) VALUES (?,?)
    '''
    for item in data:
        cursor.execute(query, (item['name'], item['description']))

def insert_intensiteit_beperking():
    data = load_data_json(intensiteit_beperking_json)
    query = '''
        INSERT INTO intensiteit_beperking (name, description) VALUES (?,?)
    '''
    for item in data:
        cursor.execute(query, (item['name'], item['description']))

def insert_beperking():
    data = load_data_json(beperking_json)
    query = '''
        INSERT INTO beperking (naam, beschrijving, type_beperking_id) VALUES (?,?,?)
    '''
    for item in data:
        cursor.execute(query, (item['naam'], item['beschrijving'], item['type_beperking_id']))

def insert_ervaringsdeskundigen():
    data = load_data_json(ervaringsdeskundige_json)
    query = '''
        INSERT INTO ervaringsdeskundigen (user_id, gebruikte_hulpmiddelen, kort_voorstellen, bijzonderheden, akkoord_met_voorwaarden, heeft_toezichthouder, naam_voogd_of_toezichthouder, emailadres_voogd_of_toezichthouder, telefoonnummer_voogd_of_toezichthouder, voorkeur_benadering, type_onderzoek, bijzonderheden_beschikbaarheid)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
    '''
    for item in data:
        cursor.execute(query, (
            item['user_id'], item['gebruikte_hulpmiddelen'], item['kort_voorstellen'], item['bijzonderheden'],
            item['akkoord_met_voorwaarden'], item['heeft_toezichthouder'], item['naam_voogd_of_toezichthouder'],
            item['emailadres_voogd_of_toezichthouder'], item['telefoonnummer_voogd_of_toezichthouder'], item['voorkeur_benadering'],
            item['type_onderzoek'], item['bijzonderheden_beschikbaarheid']))

def insert_ervaringsdeskundige_beperking():
    data = load_data_json(ervaringsdeskundige_beperking_json)
    query = '''
        INSERT INTO ervaringsdeskundige_beperkingen (ervaringsdeskundige_id, beperking_id, intensiteit_beperking_id) VALUES (?,?,?)
    '''
    for item in data:
        cursor.execute(query, (item['ervaringsdeskundige_id'], item['beperking_id'], item['intensiteit_beperking_id']))

def insert_status_onderzoek():
    data = load_data_json(status_onderzoek_json)
    query = '''
        INSERT INTO status_onderzoek (name, beschrijving) VALUES (?,?)
    '''
    for item in data:
        cursor.execute(query, (item['name'], item['beschrijving']))

def insert_type_onderzoek():
    data = load_data_json(type_onderzoek_json)
    query = '''
        INSERT INTO type_onderzoek (name, beschrijving) VALUES (?,?)
    '''
    for item in data:
        cursor.execute(query, (item['name'], item['beschrijving']))

def insert_locaties():
    data = load_data_json(locaties_json)
    query = '''
        INSERT INTO locaties (naam, beschrijving, postcode, huisnummer, stad, provincie) VALUES (?,?,?,?,?,?)
    '''
    for locatie in data:
        cursor.execute(query, (
            locatie['naam'], locatie['beschrijving'], locatie['postcode'], locatie['huisnummer'], locatie['stad'], locatie['provincie']))

def insert_onderzoek():
    data = load_data_json(onderzoek_json)
    query = '''
        INSERT INTO onderzoeken (organisatie_id, beschikbaar, beschrijving, datum_vanaf, datum_tot, locatie_id, met_beloning, beloning, max_aanmeldingen, beperking_id, 
                                 type_beperking_id, doelgroep_leeftijd_van, doelgroep_leeftijd_tot, status_onderzoek_id, type_onderzoek_id)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    '''
    for onderzoek in data:
        cursor.execute(query, (
            onderzoek['organisatie_id'], onderzoek['beschikbaar'], onderzoek['beschrijving'], onderzoek['datum_vanaf'], onderzoek['datum_tot'],
            onderzoek['locatie_id'], onderzoek['met_beloning'], onderzoek['beloning'], onderzoek['max_aanmeldingen'], onderzoek['beperking_id'], onderzoek['type_beperking_id'],
            onderzoek['doelgroep_leeftijd_van'], onderzoek['doelgroep_leeftijd_tot'], onderzoek['status_onderzoek_id'], onderzoek['type_onderzoek_id']))

def insert_organisatie():
    data = load_data_json(organisatie_json)
    query = '''
        INSERT INTO organisaties (naam, type, website, beschrijving, email, telefoonnummer, overige_details) VALUES (?,?,?,?,?,?,?)
    '''
    for organisatie in data:
        cursor.execute(query, (
            organisatie['naam'], organisatie['type'], organisatie['website'], organisatie['beschrijving'],
            organisatie['email'], organisatie['telefoonnummer'], organisatie['overige_details']))

def insert_contactpersoon():
    data = load_data_json(contactpersoon_json)
    query = '''
        INSERT INTO contactpersoon (voornaam, achternaam, telefoonnummer, email) VALUES (?,?,?,?)
    '''
    for contactpersoon in data:
        cursor.execute(query, (
            contactpersoon['voornaam'], contactpersoon['achternaam'], contactpersoon['telefoonnummer'], contactpersoon['email']))

def insert_deelname_onderzoek():
    data = load_data_json(deelname_onderzoek_json)
    query = '''
        INSERT INTO deelname_onderzoek (deelname_id, onderzoek_id, deelname_status) VALUES (?,?,?)
    '''
    for do in data:
        cursor.execute(query, (do['deelname_id'], do['onderzoek_id'], do['deelname_status']))

def insert_contactpersoon_organisatie():
    data = load_data_json(contactpersoon_organisatie_json)
    query = '''
        INSERT INTO contactpersoon_organisatie (organisatie_id, contactpersoon_id) VALUES (?,?)
    '''
    for co in data:
        cursor.execute(query, (co['organisatie_id'], co['contactpersoon_id']))

def hash_passwords():
    users = db.execute('SELECT id, password FROM users').fetchall()

    for user in users:
        plain_password = user['password']

        hashed_password = generate_password_hash(plain_password)

        db.execute('UPDATE users SET password = ? WHERE id = ?', (hashed_password, user['id']))

    db.commit()
    print("Passwords updated successfully.")

def insert_all():
    insert_users()
    insert_organisatie()
    insert_contactpersoon()
    insert_beperking()
    insert_onderzoek()
    insert_ervaringsdeskundigen()
    insert_ervaringsdeskundige_beperking()
    insert_status_onderzoek()
    insert_intensiteit_beperking()
    insert_deelname_onderzoek()
    insert_contactpersoon_organisatie()
    insert_type_onderzoek()
    insert_type_beperking()
    insert_locaties()  # Added insert_locaties to the list

if __name__ == '__main__':
    app = Flask(__name__)

    with app.app_context():
        try:
            # Connect and use the database
            db = get_db()
            cursor = db.cursor()

            # Initialize and insert data
            init_db(db, cursor)
            insert_all()
            hash_passwords()

            # Commit and close
            db.commit()
            print("Data succesvol toegevoegd aan de database.")
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            db.close()
