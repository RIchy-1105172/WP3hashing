from flask import render_template, request, redirect, url_for, flash, Blueprint, session, jsonify
from database.db import get_db 

api = Blueprint("api", __name__, template_folder="templates", static_folder="static")

def authenticate_org(api_key):
    return True # Optie om authenticatie te implementeren


@api.route('/onderzoek', methods=['POST'])
def create_onderzoek():
    data = request.json

    api_key = request.headers.get("X-API-KEY")
    organisatie_id = authenticate_org(api_key)

    if not organisatie_id:
        return jsonify({"error": "Unauthorized"}), 401

    required_fields = ["organisatie_id", "beschrijving", "datum_vanaf", "type_beperking_id"]
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    db = get_db()
    cursor = db.cursor()

    try:
        cursor.execute("""
            INSERT INTO onderzoeken 
            (organisatie_id, beschikbaar, beschrijving, datum_vanaf, datum_tot, locatie, 
             met_beloning, beloning, type_beperking_id, doelgroep_leeftijd_van, doelgroep_leeftijd_tot, 
             status_onderzoek_id, type_onderzoek_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get("organisatie_id"),
            data.get("beschikbaar"),
            data.get("beschrijving"),
            data.get("datum_vanaf"),
            data.get("datum_tot"),
            data.get("locatie"),
            data.get("met_beloning"),
            data.get("beloning"),
            data.get("type_beperking_id"),
            data.get("doelgroep_leeftijd_van"),
            data.get("doelgroep_leeftijd_tot"),
            data.get("status_onderzoek_id"),
            data.get("type_onderzoek_id")
        ))

        db.commit()
        onderzoek_id = cursor.lastrowid

        return jsonify({"message": "Onderzoek aangemaakt", "onderzoek_id": onderzoek_id}), 201

    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cursor.close()
        db.close()
    
@api.route('/onderzoeken/<int:id>/status', methods=['PATCH'])
def close_onderzoek(id):
    api_key = request.headers.get("X-API-KEY")
    organisatie_id = authenticate_org(api_key)

    if not organisatie_id:
        return jsonify({"error": "Unauthorized"}), 401

    db = get_db()
    cursor = db.cursor()

    cursor.execute("UPDATE onderzoeken SET status_onderzoek_id = 4 WHERE id = ? AND organisatie_id = ?", (id, organisatie_id))
    db.commit()

    return jsonify({"message": "Onderzoek closed successfully"}), 200