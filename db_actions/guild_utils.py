def check_guild_orders(guild_name, db):
    orders_collection = db['gathering_orders']
    guild_orders = orders_collection.find({'guild_name': guild_name, 'status': 'open'})
    return list(guild_orders)