from db_actions.user_utils import check_user

in_game_gathering_professions = ['herbalism', 'mining', 'skinning', 'fishing']

def add_gather_prof(gatherer_name, gathering_professions, db, guild_name):
    gatherers_collection = db['users']
    user, guilds = check_user(gatherer_name, db, guild_name)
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


def rm_gather_prof(gatherer_name, gathering_professions, db):
    gatherers_collection = db['users']
    user = check_user(gatherer_name, db, None)
    
    if user is None:
        print(f"gatherer {gatherer_name} does not exist in the database.")
        return f"gatherer {gatherer_name} does not exist in the database."
    
    query = {"name": gatherer_name}
    new_values = {"$pull": {"gathering": {"$in": gathering_professions}}}
    gatherers_collection.update_one(query, new_values)
    return f"Professions {gathering_professions} removed for {gatherer_name}."

def check_gathering_profession(gatherer_name, db):
    user = check_user(gatherer_name, db, None)
    professions = user['gathering']
    print(f"professions of user {professions}")

def create_gather_order(requesting_user, materials, db):
    orders_collection = db['gathering_orders']
    order_data = {
        'requesting_user': requesting_user,
        'materials': materials,
        'status': 'open',
        'completed': False
    }
    result = orders_collection.insert_one(order_data)
    return result

def close_gathering_order(order_id, db):
    orders_collection = db['gathering_orders']
    query = {'order_id': order_id}
    new_values = {'$set': {'status': 'closed', 'completed': True}}
    result = orders_collection.update_one(query, new_values)
    return result

def accept_gather_order(order_id, gatherer_name, db):
    orders_collection = db['gathering_orders']
    query = {'order_id': order_id}
    new_values = {'$set': {'gatherer_name': gatherer_name}}
    result = orders_collection.update_one(query, new_values)
    return result


