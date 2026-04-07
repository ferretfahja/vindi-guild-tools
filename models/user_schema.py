def user_schema():
    return {
        'user_id': int,
        'name': str,
        'crafting': list,  # List of crafting professions
        'gathering': list,  # List of gathering professions
        'affiliated_guilds': list  # List of guild names
    }