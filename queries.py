from os.path import curdir

from database.db import get_db
from flask import flash


def join_onderzoek_data(cursor, onderzoek_id):
    # Get everything from the onderzoek, the beperking, type_beperking and organisatie naam and beschrijving
    query = '''
        SELECT o.*, b.naam as beperking_naam, b.beschrijving as beperking_beschrijving,
        tb.name as type_beperking_naam, tb.description as type_beperking_beschrijving,
        og.naam as organisatie_naam, og.beschrijving as organisatie_beschrijving,
        so.name as status, so.beschrijving as status_beschrijving,
        l.naam as locatie_naam, l.beschrijving as locatie_beschrijving, l.postcode, l.huisnummer, l.stad, l.provincie
        FROM onderzoeken o
        LEFT JOIN beperking b ON o.beperking_id = b.id
        LEFT JOIN type_beperking tb ON b.type_beperking_id = tb.id
        LEFT JOIN organisaties og ON o.organisatie_id = og.id
        LEFT JOIN status_onderzoek so ON o.status_onderzoek_id = so.id
        LEFT JOIN locaties l ON o.locatie_id = l.locatie_id
        WHERE o.id = ?
    '''

    cursor.execute(query, (onderzoek_id,))
    row = cursor.fetchone()

    # if empty return nothing
    if row:
        return dict(row)
    else:
        return None


def get_ervaringdeskundige_details(cursor, user_id):
    query = '''
        SELECT e.*, u.*, b.*, ib.name as beperking_intensiteit, b.naam as beperking_naam, s.name as status, s.beschrijving as status_beschrijving
        FROM ervaringsdeskundigen e
        LEFT JOIN users u ON e.user_id = u.id
        LEFT JOIN ervaringsdeskundige_beperkingen eb ON e.id = eb.ervaringsdeskundige_id
        LEFT JOIN beperking b ON eb.beperking_id = b.id
        LEFT JOIN intensiteit_beperking ib ON eb.intensiteit_beperking_id = ib.id
        LEFT JOIN status_onderzoek s ON u.user_status = s.id
        WHERE e.id = ?
    '''

    cursor.execute(query, (user_id,))
    row = cursor.fetchone()
    # print("Raw Query Result:", dict(row))

    if row:
        return dict(row)
    else:
        return None


def get_deelname_onderzoek_details(cursor, onderzoek_id):
    query = '''
        SELECT do.*, u.*, o.*, so.name as status, so.beschrijving as status_beschrijving
        FROM deelname_onderzoek do
        LEFT JOIN users u ON do.deelname_id = u.id
        LEFT JOIN onderzoeken o ON do.onderzoek_id = o.id
        LEFT JOIN status_onderzoek so ON do.deelname_status = so.id
        WHERE do.onderzoek_id = ?
    '''

    cursor.execute(query, (onderzoek_id,))
    rows = cursor.fetchall()

    if rows:
        results = []
        for row in rows:
            result = {key: row[key] for key in row.keys()}
            results.append(result)
        print("Processed Query Results:", results)
        return results
    else:
        return False


def get_onderzoek_details(cursor, zoek_filters=None):
    query = 'SELECT * FROM onderzoeken WHERE 1=1'
    query_filters = []
    query_sort = ' ORDER BY CASE WHEN status_onderzoek_id = 3 THEN 0 ELSE 1 END'


    if zoek_filters and 'locatie_id' in zoek_filters and zoek_filters['locatie_id']:
        query += ' AND locatie_id = ?'
        query_filters.append((zoek_filters['locatie_id']))

    if zoek_filters and 'doelgroep_id' in zoek_filters and zoek_filters['doelgroep_id']:
        query += ' AND type_beperking_id = ?'
        query_filters.append((zoek_filters['doelgroep_id']))

    if zoek_filters and 'status_id' in zoek_filters and zoek_filters['status_id']:
        query += ' AND status_onderzoek_id = ?'
        query_filters.append((zoek_filters['status_id']))

    query += query_sort
    print(f'filters: {query} {query_filters}')

    onderzoeken = cursor.execute(query, query_filters).fetchall()
    onderzoeken_with_details = []
    # loop through all the onderzoeken
    # convert the onderzoek in a dict since you cannot update a row
    # Use the onderzoek id to get the correct beperking and type_beperking
    # If there is data "update" the dict otherwise "N/A"
    # Create new list with updated details
    for onderzoek in onderzoeken:
        onderzoek_dict = dict(onderzoek)

        onderzoek_details = join_onderzoek_data(cursor, onderzoek['id'])
        onderzoek_aanmeldingen = get_total_aanmeldingen(cursor, onderzoek['id'])
        print(f'onderzoek {onderzoek['id']}: {onderzoek_aanmeldingen}')

        if onderzoek_details:
            onderzoek_dict.update({
                'beperking_naam': onderzoek_details.get('beperking_naam', 'N/A'),
                'beperking_beschrijving': onderzoek_details.get('beperking_beschrijving', 'N/A'),
                'type_beperking_naam': onderzoek_details.get('type_beperking_naam', 'N/A'),
                'type_beperking_beschrijving': onderzoek_details.get('type_beperking_beschrijving', 'N/A'),
                'organisatie_naam': onderzoek_details.get('organisatie_naam', 'N/A'),
                'organisatie_beschrijving': onderzoek_details.get('organisatie_beschrijving', 'N/A'),
                'status': onderzoek_details.get('status', 'N/A'),
                'status_beschrijving': onderzoek_details.get('status_beschrijving', 'N/A'),
                'locatie_naam': onderzoek_details.get('locatie_naam', 'N/A'),
                'locatie_beschrijving': onderzoek_details.get('locatie_beschrijving', 'N/A'),
                'postcode': onderzoek_details.get('postcode', 'N/A'),
                'huisnummer': onderzoek_details.get('huisnummer', 'N/A'),
                'stad': onderzoek_details.get('stad', 'N/A'),
                'provincie': onderzoek_details.get('provincie', 'N/A'),
                'aanmeldingen': onderzoek_aanmeldingen,
            })

            onderzoeken_with_details.append(onderzoek_dict)

    return onderzoeken_with_details


def create_user(username, email, password, voornaam, achternaam, postcode, geslacht, telefoonnummer, geboortedatum):
    try:
        db = get_db()

        cursor = db.cursor()

        query = 'INSERT INTO users (username, email, password, voornaam, achternaam, postcode, geslacht, telefoonnummer, geboortedatum, user_status, is_mod) VALUES (?,?,?,?,?,?,?,?,?,3,1)'
        cursor.execute(query, (
        username, email, password, voornaam, achternaam, postcode, geslacht, telefoonnummer, geboortedatum))

        db.commit()

        cursor.close()
        db.close()
        print(f'succes creating new user')
        flash('User created!', 'success')
    except Exception as e:
        print(f'Error: {e}')
        flash('Creating user failed', 'failed')


def get_onderzoek_status(cursor):
    query = '''SELECT * FROM status_onderzoek'''
    cursor.execute(query)
    statussen = cursor.fetchall()
    return statussen


def get_status_name(cursor, status_id):
    cursor.execute("SELECT * FROM status_onderzoek WHERE id = ?", (status_id,))
    data = cursor.fetchone()
    return data


def get_locaties(cursor):
    cursor.execute("SELECT * FROM locaties")
    locaties = cursor.fetchall()
    return locaties

def get_total_aanmeldingen(cursor, onderzoek_id):
    cursor.execute("SELECT COUNT(*) FROM deelname_onderzoek WHERE onderzoek_id = ?", (onderzoek_id,))
    result = cursor.fetchone()
    return result[0] if result else 0
