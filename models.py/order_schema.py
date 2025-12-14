
def crafting_order_schema():
    return {
        'order_id': int,
        'user': str,
        'item': str,
        'quantity': int,
        'status': str, # e.g., 'open', 'closed'
        'completed': bool,
        'crafter_name': str
    }
    
def gathering_order_schema():
    return {
        'order_id': int,
        'user': str,
        'materials': list,
        'status': str, # e.g., 'open', 'closed'
        'completed': bool,
        'gatherer_name': str
    }