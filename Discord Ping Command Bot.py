import discord # This imports the discord.py library if you don't have it installed please do, for windows open up command prompt or powershell, (basically your terminal, forgive me I don't use windows) next run "pip install discord.py" Notes on this: for this you NEED pyhton, also when in terminal (not sure about windows but I'll mention it) do NOT try to copy or paste without also holding down shift, as in my expierence ctrl+c just stops to proccess you have running.
from discord.ext import commands
from discord import app_commands # These two lines tell discord what we want from it besides basics, for app_commands thats for well slash commands and for commands thats just prefix commands.

with open("", "r") as f: # In the "" is a file destination for a txt file for instance "/home/user/downloads/token.txt" this would work. This line simply opens the text file and tells the code how to read it.
    TOKEN = f.read().strip() # Just reading it here too.

intents = discord.Intents.default() # This is required for discord.py now, you have to set your intents in the code.
intents.message_content = True # This one allows your bot to see messages content, the reason I added this is because I'm writing two example commands, one is a prefix command, one is a slash. Note: slash commands do NOT sync instantly, they can take up to an hour to sync globaly.
bot = commands.Bot(command_prefix="m!", intents=intents) # Here is actually rather simple, this is where you choose your prefix. For this bot I've choosen for you, but you can change it by changing what appears in the quotes. It is case sensative currently, but this can also be changed. if we add "case_insensitive=True," after the first commma in total it would loook like, "bot = commands.Bot(command_prefix="m!", case_insensitive=True, intents=intents)".

@bot.event # This just defines an event if I'm correct, I know it works, but I'm gonna be honest I haven't read about it in a while.
async def on_ready(): # Here we define that the "event" is on ready this just means on startup do this.
    print(f"[✓]Logged in as {bot.user}") # This prints in your console, that the bot has logged in. I normally add this to make sure my on ready is working.
    synced = await bot.tree.sync() # Defines synced, but also syncs our commands in the bot tree.
    print(f"[✓] synced {len(synced)} slash commands.") # This just tells us in console our commands were synced and how many were synced.
    await bot.change_presence(status=discord.Status.online) # Here we just tell the bot to change it's status, in this case to online, this is not the activitys like listing to on spotify, it's the statuses like do not disturb away off line those.

@bot.command() # Okay so here we are starting our command.
async def ping(ctx): # Here we define our command and what it needs, for this command we only need context (ctx).
    pong_time = round(bot.latency * 1000) # Here we are defining the variable named "pong_time" we then have to get the latency so we can tell how long it took, discord gives latency in seconds, well thats not good if we want milliseconds, so we times it by 1000 to get a whole number.
    await ctx.send(f"Pong in `{pong_time}ms`") # Here ctx.send tells the bot what to send. "{pong_time}" tells it not to just say pong_time but what pong_time is.

@bot.tree.command(name="ping", description="See how long it takes the bot to respond.") # Okay this is a little bit more complicated in my opinion, you have to just write a name and description... Yeah that's it's that simple. Anyways to register a command as a slash command we need to first register it to our bot tree simple enough we just say so in the decorator, the decorator we used for the prefix command was "@bot.command()" here to tell the bot we want a slash command it's "@bot.tree.command".
async def slash_ping(interaction: discord.Interaction): # Here we can't use ctx so we have to use discord.Interaction.
    pong_time = round(bot.latency * 1000) # Same as last time.
    await interaction.response.send_message(f"Pong in `{pong_time}ms`") # Mainly the same but using interaction.response.send_message complicated I just wish it could be ctx.

bot.run(TOKEN) # This tells the bot to start it should be your last line. Also since we defined TOKEN earlier it's running it using what's in the txt file, so the only thing in there should be the token.
