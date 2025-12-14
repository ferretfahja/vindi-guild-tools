def return_user_orders(user_name, db):
    orders_collection = db['orders']
    orders = list(orders_collection.find({'user': user_name}))
    return orders