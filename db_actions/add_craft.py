in_game_crafting_professions = ['blacksmithing', 'cooking', 'enchanting', 
                               'engineering', 'inscription', 'jewelcrafting', 
                               'leatherworking', 'tailoring', 'alchemy']

def add_craft_to_db(crafter_name, crafting_professions, db, guild_name):
    crafters_collection = db['users']
    user = check_user(crafter_name, db, guild_name)
    print(user)
    print(crafting_professions)
    
    for profession in crafting_professions:
        if profession.lower() not in in_game_crafting_professions:
            print(f"Error: {profession} is not a valid crafting profession.")
            return f"Error: {profession} is not a valid crafting profession."
    
    
    if user is not None:
        print(f"Crafter {crafter_name} already exists in the database.")

        query = {"name": crafter_name}
        new_values = {"$addToSet": {"crafting": {"$each": crafting_professions}}}
        crafters_collection.update_one(query, new_values)
        return f"Professions updated for existing {crafter_name} with {crafting_professions}."

    else:
        crafter_data = {
            'name': crafter_name,
            'crafting': crafting_professions,
            'affiliated_guilds': [guild_name]
        }
        crafters_collection.insert_one(crafter_data)
        return f"new crafter {crafter_name} added to the database with {crafting_professions}."



def check_user(crafter_name, db, guild_name):
    crafters_collection = db['users']
    existing_crafter = crafters_collection.find_one({'name': crafter_name})
    return existing_crafter

