from db_actions.user_utils import check_user
from db_actions.guild_utils import check_guild

in_game_crafting_professions = ['blacksmithing', 'cooking', 'enchanting', 
                               'engineering', 'inscription', 'jewelcrafting', 
                               'leatherworking', 'tailoring', 'alchemy']

def add_craft_prof(crafter_name, crafting_professions, db, guild_name):
    crafters_collection = db['users']
    user, guilds = check_user(crafter_name, db, guild_name)
    print(user)
    print(guilds)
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
    
    
def rm_craft_prof(crafter_name, crafting_professions, db):
    crafters_collection = db['users']
    user = check_user(crafter_name, db, None)
    
    if user is None:
        print(f"Crafter {crafter_name} does not exist in the database.")
        return f"Crafter {crafter_name} does not exist in the database."
    
    query = {"name": crafter_name}
    new_values = {"$pull": {"crafting": {"$in": crafting_professions}}}
    crafters_collection.update_one(query, new_values)
    return f"Professions {crafting_professions} removed for {crafter_name}."

def check_crafting_profession(crafter_name, db):
    user = check_user(crafter_name, db, None)
    professions = user['crafting']
    print(f"professions of user {professions}")    
    
def create_craft_order(requesting_user, item, quantity, db):
    orders_collection = db['crafting_orders']
    order_data = {
        'requesting_user': requesting_user,
        'item': item,
        'quantity': quantity,
        'status': 'open'
    }
    result = orders_collection.insert_one(order_data)
    return result

def close_crafting_order(order_id, db):
    orders_collection = db['crafting_orders']
    query = {'order_id': order_id}
    new_values = {'$set': {'status': 'closed'}}
    result = orders_collection.update_one(query, new_values)
    return result

def accept_craft_order(order_id, crafter_name, db):
    orders_collection = db['crafting_orders']
    query = {'order_id': order_id}
    new_values = {'$set': {'crafter_name': crafter_name}}
    result = orders_collection.update_one(query, new_values)
    return result


