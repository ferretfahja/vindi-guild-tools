def return_guild_orders(db):
    orders_collection = db['orders']
    orders = list(orders_collection.find({'status': 'open'}))
    return orders