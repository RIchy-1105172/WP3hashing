def get_onderzoek_details(cursor, onderzoek_id):
    #Get everything from the onderzoek, the beperking, type_beperking and organisatie naam and beschrijving
    query = '''
        SELECT o.*, b.naam as beperking_naam, b.beschrijving as beperking_beschrijving,
        tb.name as type_beperking_naam, tb.description as type_beperking_beschrijving,
        og.naam as organisatie_naam, og.beschrijving as organisatie_beschrijving,
        so.name as status, so.beschrijving as status_beschrijving
        FROM onderzoeken o
        LEFT JOIN beperking b ON o.beperking_id = b.id
        LEFT JOIN type_beperking tb ON b.type_beperking_id = tb.id
        LEFT JOIN organisaties og ON o.organisatie_id = og.id
        LEFT JOIN status_onderzoek so ON o.status_onderzoek_id = so.id
        WHERE o.id = ?
    '''

    cursor.execute(query, (onderzoek_id,))
    row = cursor.fetchone()

    #if empty return nothing
    if row:
        return dict(row)
    else:
        return None


