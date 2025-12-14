def create_open_order_in_db(order_details, db):
    orders_collection = db['orders']
    order_data = {
        'details': order_details,
        'status': 'open'
    }
    result = orders_collection.insert_one(order_data)
    return result