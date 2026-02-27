def check_guild_orders(guild_name, db):
    orders_collection = db['gathering_orders']
    guild_orders = orders_collection.find({'guild_name': guild_name, 'status': 'open'})
    return list(guild_orders)


# check for existing guild in the user, add to list if guild does not exist
# if guild exists continue with the rest of the function
def check_guild(guild_name, db):
    guilds_collection = db['guilds']
    existing_guild = guilds_collection.find_one({'name': guild_name})
    return existing_guild