def add_craft_order_to_db(crafter_name, crafting_professions, db):
    crafters_collection = db['users']
    crafter_data = {
        'name': crafter_name,
        'professions': crafting_professions.split(',')  # Assuming professions are comma-separated
    }
    result = crafters_collection.insert_one(crafter_data)
    return result