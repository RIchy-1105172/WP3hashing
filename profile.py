from database import get_db


def __init__(self):
    database = get_db()

def show_all_profiles(self):
    result = self.cursor.execute("SELECT voornaam, achternaam, postcode, emailadres, telefoonnummer, geboortedatum FROM ervaringsdeskundigen").fetchall()
    return result