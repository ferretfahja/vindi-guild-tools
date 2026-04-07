from db_actions.guild_utils import check_guild

def check_user(gatherer_name, db, guild_name):
    gatherers_collection = db['users']
    existing_gatherer = gatherers_collection.find_one({'name': gatherer_name})
    existing_guild = check_guild(guild_name, db)
    return existing_gatherer, existing_guild


def check_user_orders(user_name, db):
    orders_collection = db['orders']
    
    orders = list(orders_collection.find({'requesting_user': user_name}))
    
    return {
       'orders': orders
    }