def close_order_in_db(order_id, db):
    orders_collection = db['orders']
    result = orders_collection.update_one(
        {'order_id': order_id},
        {'$set': {'status': 'closed'}}
    )
    return result