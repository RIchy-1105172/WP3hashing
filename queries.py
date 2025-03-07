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

def get_ervaringdeskundige_details(cursor, user_id):
    query = '''
        SELECT e.*, u.*, b.*, ib.name as beperking_intensiteit, b.naam as beperking_naam
        FROM ervaringsdeskundigen e
        LEFT JOIN users u ON e.user_id = u.id
        LEFT JOIN ervaringsdeskundige_beperkingen eb ON e.id = eb.ervaringsdeskundige_id
        LEFT JOIN beperking b ON eb.beperking_id = b.id
        LEFT JOIN intensiteit_beperking ib ON eb.intensiteit_beperking_id = ib.id
        WHERE e.id = ?
    '''

    cursor.execute(query, (user_id,))
    row = cursor.fetchone()
    print("Raw Query Result:", dict(row))

    if row:
        return dict(row)
    else:
        return None

def get_deelname_onderzoek_details(cursor, user_id):
    query='''
        SELECT do.*, u.*, o.*
        FROM deelname_onderzoek do
        LEFT JOIN users u ON do.deelname_id = u.id
        LEFT JOIN onderzoeken o ON do.onderzoek_id = o.id
        WHERE do.deelname_id = ?
    '''

    cursor.execute(query, (user_id,))
    row = cursor.fetchone()
    print("Raw Query Result:", dict(row))

    if row:
        return dict(row)
    else:
        return None