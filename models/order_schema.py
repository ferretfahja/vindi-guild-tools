def order_schema():
    return {
        'order_id': int,
        'requesting_user': str,
        'type': str, # 'crafting' or 'gathering'
        'guild_name': str,
        'details': dict,
        'status': str, # e.g., 'open', 'closed'
        'completed': bool,
        'worker_name': str # crafter or gatherer
    }