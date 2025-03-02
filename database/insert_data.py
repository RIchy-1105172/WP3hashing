import json
from flask import Flask
from database.db import get_db

users_json = 'database/json/users.json'
type_beperking_json = 'database/json/type_beperking.json'
intensiteit_beperking_json = 'database/json/intensiteit_beperking.json'
beperking_json = 'database/json/beperking.json'
benadering_ervaringsdeskundige_json = 'database/json/benadering_ervaringsdeskundige.json'
ervaringsdeskundige_json = 'database/json/ervaringsdeskundigen.json'
ervaringsdeskundige_beperking_json = 'database/json/ervaringsdeskundige_beperking.json'
status_onderzoek_json = 'database/json/status_onderzoek.json'
type_onderzoek_json = 'database/json/type_onderzoek.json'
onderzoek_json = 'database/json/onderzoeken.json'
organisatie_json = 'database/json/organisaties.json'
contactpersoon_json = 'database/json/contactpersonen.json'
contactpersoon_organisatie_json = 'database/json/contactpersoon_organisatie.json'


def load_data_json(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data

def insert_users():
    data = load_data_json(users_json)

    query = '''
        INSERT INTO users (username, email, password, voornaam, achternaam, postcode, geslacht, telefoonnummer, geboortedatum
        ) VALUES (?,?,?,?,?,?,?,?,?)
    '''

    for user in data:
        cursor.execute(query, (
            user['username'], user['email'], user['password'], user['voornaam'],
            user['achternaam'], user['postcode'], user['geslacht'],
            user['telefoonnummer'], user['geboortedatum']))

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
        INSERT INTO beperking (naam, type_beperking_id, intensiteit_beperking_id) VALUES (?,?,?)
    '''

    for item in data:
        cursor.execute(query, (
            item['naam'], item['type_beperking_id'], item['intensiteit_beperking_id']))

def insert_benadering_ervaringsdeskundige():
    data = load_data_json(benadering_ervaringsdeskundige_json)

    query = '''
        INSERT INTO benadering_ervaringsdeskundige (name, beschrijving) VALUES (?,?)
    '''

    for item in data:
        cursor.execute(query, (item['name'], item['beschrijving']))

def insert_ervaringsdeskundigen():
    data = load_data_json(ervaringsdeskundige_json)

    query = '''
        INSERT INTO ervaringsdeskundigen (gebruikte_hulpmiddelen, kort_voorstellen, bijzonderheden, akkoord_met_voorwaarden, heeft_toezichthouder, naam_voogd_of_toezichthouder, emailadres_voogd_of_toezichthouder, telefoonnummer_voogd_of_toezichthouder, voorkeur_benadering, type_onderzoek, bijzonderheden_beschikbaarheid, beperking_id, voorkeur_benadering_id
        ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)
    '''

    for item in data:
        cursor.execute(query, (
            item['gebruikte_hulpmiddelen'], item['kort_voorstellen'], item['bijzonderheden'], item['akkoord_met_voorwaarden'],
            item['heeft_toezichthouder'], item['naam_voogd_of_toezichthouder'], item['emailadres_voogd_of_toezichthouder'],
            item['telefoonnummer_voogd_of_toezichthouder'], item['voorkeur_benadering'], item['type_onderzoek'],
            item['bijzonderheden_beschikbaarheid'], item['beperking_id'], item['voorkeur_benadering_id']
        ))

def insert_ervaringsdeskundige_beperking():
    data = load_data_json(ervaringsdeskundige_beperking_json)

    query = '''
        INSERT INTO ervaringsdeskundige_beperkingen (ervaringsdeskundige_id, beperking_id) VALUES (?,?)
    '''

    for item in data:
        cursor.execute(query, (item['ervaringsdeskundige_id'], item['beperking_id']))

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

def insert_onderzoek():
    data = load_data_json(onderzoek_json)

    query = '''
        INSERT INTO onderzoeken (beschikbaar, beschrijving, datum_vanaf, datum_tot, locatie, met_beloning, beloning,
                                 doelgroep_leeftijd_van, doelgroep_leeftijd_tot, status_onderzoek_id, type_onderzoek_id)
        VALUES (?,?,?,?,?,?,?,?,?,?,?)
    '''

    for onderzoek in data:
        cursor.execute(query, (
            onderzoek['beschikbaar'], onderzoek['beschrijving'], onderzoek['datum_vanaf'], onderzoek['datum_tot'],
            onderzoek['locatie'], onderzoek['met_beloning'], onderzoek['beloning'], onderzoek['doelgroep_leeftijd_van'],
            onderzoek['doelgroep_leeftijd_tot'], onderzoek['status_onderzoek_id'], onderzoek['type_onderzoek_id']))

def insert_organisatie():
    data = load_data_json(organisatie_json)

    query = '''
        INSERT INTO organisaties (naam, type, website, beschrijving, email, telefoonnummer, overige_details) VALUES (?,?,?,?,?,?,?)
    '''

    for organisatie in data:
        cursor.execute(query, (
            organisatie['naam'], organisatie['type'], organisatie['website'], organisatie['beschrijving'], organisatie['email'],
            organisatie['telefoonnummer'], organisatie['overige_details']))

def insert_contactpersoon():
    data = load_data_json(contactpersoon_json)

    query = '''
        INSERT INTO contactpersoon (voornaam, achternaam, telefoonnummer, email) VALUES (?,?,?,?)
    '''

    for contactpersoon in data:
        cursor.execute(query, (
            contactpersoon['voornaam'], contactpersoon['achternaam'], contactpersoon['telefoonnummer'], contactpersoon['email']))

def insert_contactpersoon_organisatie():
    data = load_data_json(contactpersoon_organisatie_json)
    query = '''
        INSERT INTO contactpersoon_organisatie (organisatie_id, contactpersoon_id) VALUES (?,?)
    '''
    for co in data:
        cursor.execute(query, (
            co['organisatie_id'], co['contactpersoon_id']))

if __name__ == '__main__':
    app = Flask(__name__)

    with app.app_context():
        # 5C: Connect, Cursor, Change, Commit, Close
        # Connect
        db = get_db()
        # Cursor
        cursor = db.cursor()

        # Change
        insert_users()
        insert_organisatie()
        insert_contactpersoon()
        insert_beperking()
        insert_onderzoek()
        insert_ervaringsdeskundigen()
        insert_ervaringsdeskundige_beperking()
        insert_status_onderzoek()
        insert_intensiteit_beperking()
        insert_benadering_ervaringsdeskundige()
        insert_contactpersoon_organisatie()
        insert_type_onderzoek()
        insert_type_beperking()

        # Commit
        db.commit()

        # Close
        cursor.close()
        db.close()
        print("Data succesvol toegevoegd aan de database.")
