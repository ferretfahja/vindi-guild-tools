in_game_gathering_professions = ['herbalism', 'mining', 'skinning', 'fishing']



def add_gather_to_db(gatherer_name, gathering_professions, db, guild_name):
    gatherers_collection = db['users']
    user = check_user(gatherer_name, db, guild_name)
    print(user)
    print(gathering_professions)
    
    for profession in gathering_professions:
        if profession.lower() not in in_game_gathering_professions:
            print(f"Error: {profession} is not a valid gathering profession.")
            return f"Error: {profession} is not a valid gathering profession."
    
    
    if user is not None:
        print(f"gatherer {gatherer_name} already exists in the database.")

        query = {"name": gatherer_name}
        new_values = {"$addToSet": {"gathering": {"$each": gathering_professions}}}
        gatherers_collection.update_one(query, new_values)
        return f"Professions updated for existing {gatherer_name} with {gathering_professions}."

    else:
        gatherer_data = {
            'name': gatherer_name,
            'gathering': gathering_professions,
            'affiliated_guilds': [guild_name]
        }
        gatherers_collection.insert_one(gatherer_data)
        return f"new gatherer {gatherer_name} added to the database with {gathering_professions}."



def check_user(gatherer_name, db, guild_name):
    gatherers_collection = db['users']
    existing_gatherer = gatherers_collection.find_one({'name': gatherer_name})
    return existing_gatherer

