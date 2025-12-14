import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import logging
from db_actions.database import get_database, close_mongo_client
from db_actions.add_craft import add_craft_to_db
from db_actions.add_gather import add_gather_to_db

load_dotenv()

TOKEN = os.getenv('VINDI_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

intents = discord.Intents.default()
intents.guilds = True  # Required to access guild information
intents.messages = True # Required for message content in commands if needed
intents.message_content = True # Required for message content in commands if needed


bot = commands.Bot(command_prefix='vindi ', intents=intents)

vindi_db = get_database(db_name='vindi')

@bot.command(name='addcraft')
async def add_craft(ctx, crafting_professions: str):
    crafter = ctx.author.display_name  # The user who invoked the command
    craft_list = crafting_professions.split(',')
    
    if ctx.guild:  # Check if the command was used in a guild (server)
        server_name = ctx.guild.name
    else:
        await ctx.send("This command can only be used in a server.")
        
    crafter_added = add_craft_to_db(crafter, craft_list, vindi_db, server_name)

    await ctx.send(crafter_added)
    
@bot.command(name='addgather')
async def add_craft(ctx, gathering_professions: str):
    gatherer = ctx.author.display_name  # The user who invoked the command
    gather_list = gathering_professions.split(',')
    
    if ctx.guild:  # Check if the command was used in a guild (server)
        server_name = ctx.guild.name
    else:
        await ctx.send("This command can only be used in a server.")
        
    gather_added = add_gather_to_db(gatherer, gather_list, vindi_db, server_name)

    await ctx.send(gather_added)

@bot.command(name='craftorder', help='Place an order for an item or item(s)')
async def place_order(ctx, item: str, quantity: int = 1):
    await ctx.send(f'Hello! You mentioned {item}.')

@bot.command(name='gatherorder', help='Create an order for some materials that someone else may gather')
async def place_gather(ctx, items: dict):
    await ctx.send(f'Hello you want {items} gathered')

@bot.command(name='myorders', help='Lists your orders')
async def list_user_orders(ctx):
    await ctx.send('Here are your orders:')

@bot.command(name='listorders', help='Lists all currently open orders')
async def list_all_orders(ctx):
    await ctx.send('Here are all currently open orders for your guild')

@bot.command(name='completeorder', help='Mark an order as complete')
async def complete_order(ctx, order_id: int):
    await ctx.send(f'Order {order_id} marked as complete.')

bot.run(TOKEN)
