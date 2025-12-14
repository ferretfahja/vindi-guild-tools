def add_gather_to_db(gatherer_name, gathering_professions, db):
    gatherers_collection = db['users']
    gatherer_data = {
        'name': gatherer_name,
        'professions': gathering_professions.split(',')  # Assuming professions are comma-separated
    }
    result = gatherers_collection.insert_one(gatherer_data)
    return result