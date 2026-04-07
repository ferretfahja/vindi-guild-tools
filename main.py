import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import logging
from db_actions.database import get_database, close_mongo_client
from db_actions.crafting_professions import add_craft_prof, rm_craft_prof, accept_craft_order, create_craft_order
from db_actions.gathering_professions import add_gather_prof, rm_gather_prof, accept_gather_order, create_gather_order
from db_actions.user_utils import check_user_orders
from db_actions.guild_utils import check_guild_orders

load_dotenv()

TOKEN = os.getenv('VINDI_TOKEN')
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

intents = discord.Intents.default()
intents.guilds = True  # Required to access guild information
intents.messages = True # Required for message content in commands if needed
intents.message_content = True # Required for message content in commands if needed

bot = commands.Bot(command_prefix='vindi ', intents=intents, help_command=None)
vindi_db = get_database(db_name='vindi')

@bot.command(name='addcraft')
async def add_craft(ctx, crafting_professions: str):
    crafter = ctx.author.display_name  # The user who invoked the command
    craft_list = crafting_professions.split(',')
    
    if ctx.guild:  # Check if the command was used in a guild (server)
        server_name = ctx.guild.name
    else:
        await ctx.send("This command can only be used in a server.")
        
    crafter_added = add_craft_prof(crafter, craft_list, vindi_db, server_name)

    await ctx.send(crafter_added)
    
@bot.command(name='rmcraft')
async def remove_craft(ctx, crafting_professions: str):
    crafter = ctx.author.display_name  # The user who invoked the command
    craft_list = crafting_professions.split(',')
    
    if ctx.guild:  # Check if the command was used in a guild (server)
        server_name = ctx.guild.name
    else:
        await ctx.send("This command can only be used in a server.")
        
    craft_removed = rm_craft_prof(crafter, craft_list, vindi_db)

    await ctx.send(craft_removed)
 
@bot.command(name='addgather')
async def add_craft(ctx, gathering_professions: str):
    gatherer = ctx.author.display_name  # The user who invoked the command
    gather_list = gathering_professions.split(',')
    
    if ctx.guild:  # Check if the command was used in a guild (server)
        server_name = ctx.guild.name
    else:
        await ctx.send("This command can only be used in a server.")
        
    gather_added = add_gather_prof(gatherer, gather_list, vindi_db, server_name)

    await ctx.send(gather_added)

@bot.command(name='rmgather')
async def add_craft(ctx, gathering_professions: str):
    gatherer = ctx.author.display_name  # The user who invoked the command
    gather_list = gathering_professions.split(',')
    
    if ctx.guild:  # Check if the command was used in a guild (server)
        server_name = ctx.guild.name
    else:
        await ctx.send("This command can only be used in a server.")
        
    gather_removed = rm_gather_prof(gatherer, gather_list, vindi_db)

    await ctx.send(gather_removed)
    
@bot.command(name='ordercraft', help='Place an order for an item or item(s)')
async def place_order(ctx, item: str, quantity: int = 1):
    create_craft_order(ctx.author.display_name, item, quantity, vindi_db)
    await ctx.send(f'Hello! You mentioned {item}.')

@bot.command(name='ordergather', help='Create an order for some materials that someone else may gather')
async def place_gather(ctx, items: dict):
    create_gather_order(ctx.author.display_name, items, vindi_db)
    await ctx.send(f'Hello you want {items} gathered')

@bot.command(name='myorders', help='Lists your orders')
async def list_user_orders(ctx):
    requestor = ctx.author.display_name  # The user who invoked the command
    user_orders = check_user_orders(requestor, vindi_db)
    await ctx.send('Here are your orders: {user_orders}')

@bot.command(name='guildorders', help='Lists all currently open orders')
async def list_all_orders(ctx):
    guild_orders = check_guild_orders(ctx.guild.name, vindi_db)
    await ctx.send('Here are all currently open orders for your guild {guild_orders}.')
    
@bot.command(name='acceptcraft', help='Mark an order as complete')
async def complete_order(ctx, order_id: int):
    worker_name = ctx.author.display_name  # The user who invoked the command
    craft_accept = accept_craft_order(order_id, worker_name, vindi_db)
    print(craft_accept)
    await ctx.send(f'Order {order_id} marked as accepted by {worker_name}')
    
@bot.command(name='acceptgather', help='Mark an order as complete')
async def complete_order(ctx, order_id: int):
    worker_name = ctx.author.display_name  # The user who invoked the command
    gather_accept = accept_gather_order(order_id, worker_name, vindi_db)
    print(gather_accept)
    await ctx.send(f'Order {order_id} marked as accepted by {worker_name}')

@bot.command(name='completecraft', help='Mark an order as complete')
async def complete_order(ctx, order_id: int):
    worker_name = ctx.author.display_name  # The user who invoked the command
    await ctx.send(f'Order {order_id} marked as completed by {worker_name}.')
    
@bot.command(name='completegather', help='Mark an order as complete')
async def complete_order(ctx, order_id: int):
    worker_name = ctx.author.display_name  # The user who invoked the command
    await ctx.send(f'Order {order_id} marked as completed by {worker_name}.')


@bot.command(name='help', help='Send the commands document to you via private message')
async def send_help(ctx):
    try:
        with open('DISCORD_COMMANDS.md', 'r') as f:
            content = f.read()
    except Exception:
        await ctx.author.send('Sorry — help file is unavailable.')
        await ctx.send('Unable to send help: help file not found.')
        return
    # Convert basic Markdown to Discord-friendly formatting:
    #  - Convert headings (lines starting with '#') to bold text
    #  - Preserve code fences (``` ... ```) so code blocks render
    def md_to_discord(md_text: str) -> str:
        out_lines = []
        in_code = False
        for line in md_text.splitlines():
            stripped = line.lstrip()
            if stripped.startswith('```'):
                # toggle code block state and keep fence as-is
                in_code = not in_code
                out_lines.append(stripped)
                continue

            if in_code:
                out_lines.append(line)
                continue

            if stripped.startswith('#'):
                # convert headers to bold (Discord doesn't support header sizes)
                header = stripped.lstrip('#').strip()
                if header:
                    out_lines.append(f"**{header}**")
                else:
                    out_lines.append('')
                continue

            out_lines.append(line)

        return '\n'.join(out_lines)

    formatted = md_to_discord(content)

    try:
        # Discord DM limit is 2000 characters; if the formatted text fits, send it.
        if len(formatted) <= 1900:
            await ctx.author.send(formatted)
        else:
            # If too long, attach the original file so formatting is preserved locally
            await ctx.author.send("The commands are a bit long — attaching the markdown file.")
            with open('DISCORD_COMMANDS.md', 'rb') as f:
                await ctx.author.send(file=discord.File(f, 'DISCORD_COMMANDS.md'))
    except discord.Forbidden:
        await ctx.send(f"{ctx.author.mention}, I couldn't DM you. Please enable DMs from server members.")
        return

    await ctx.send(f"{ctx.author.mention}, I've sent you a DM with the bot commands.")

bot.run(TOKEN)
