import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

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

@bot.command(name='complete', help='Mark an order as complete')
async def complete_order(ctx, order_id: int):
    await ctx.send(f'Order {order_id} marked as complete.')

@bot.command(name='addcrafter')
async def add_crafter(ctx, crafter_name: str, crafting_professions: list)
    await ctx.send(f'Successfully added {crafter_name} to the following professions {crafting_professions}')

bot.run(TOKEN)
