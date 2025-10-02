import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import requests
import random

load_dotenv()
token = os.getenv("DISCORD_TOKEN")

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='?', intents=intents)

secret_role = 'طبور العيش'
Qualified_role = ['الخلاط', '🍊وزير البرتقان', '🍓لواء اول فريق فراولة', '🍊القائد الاعلى للبرتقان', '🧃شريك الفرغلى', '🍹الفرغلى']

@bot.event
async def on_ready():
    print(f'{bot.user.name} is ready to give some backshots !')
    
@bot.event
async def on_member_join(member):
    await member.send(f'Welcome to the server, {member.name} !')
    role = discord.utils.get(member.guild.roles, name=secret_role)
    if role:
        await member.add_roles(role)
        print(f'Assigned role {role.name} to {member.name}')
    else:
        print(f'Role {secret_role} not found!') 
        
yasser1 = 1161293795330117652
yasser2 = 1247827361223934006
shehab = 466117702327730178
Honda = 862788090786873364
a3nab = 1061878238458167387
Nito = 559016588099977226
Bassem = 744685910037364878
abdullah = 870198094887813160

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if bot.user.mentioned_in(message):
        await message.channel.send(f'Yo! {message.author.mention} You Called My Guy ?')
        if message.author.id == yasser1 or message.author.id == yasser2:
            await message.channel.send("Gae, T3ala Mac Mac")
        elif message.author.id == shehab:
            await message.channel.send("Femboy")
        elif message.author.id == Honda:
            await message.channel.send("Honda خربانه")
        elif message.author.id == a3nab:
            await message.channel.send("A3nab حمضان")
        elif message.author.id == Nito:
            await message.channel.send("Too Horny")
        elif message.author.id == Bassem:
            await message.channel.send("كفايه صياح")
        elif message.author.id == abdullah:
            await message.channel.send("Touch Some Grass")
        
    await bot.process_commands(message)
    
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hello {ctx.author.mention}!')
    
@bot.command()
async def assign(ctx):
    role = discord.utils.get(ctx.guild.roles, name=secret_role)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f'Role {role.name} assigned to {ctx.author.mention}!')
    else:
        await ctx.send(f'Role {secret_role} not found!')
        
@bot.command()
async def remove(ctx):
    role = discord.utils.get(ctx.guild.roles, name=secret_role)
    if role:
        await ctx.author.remove_roles(role)
        await ctx.send(f'Role {role.name} removed from {ctx.author.mention}!')
    else:
        await ctx.send(f'Role {secret_role} not found!')
        
@bot.command()
@commands.has_any_role(*Qualified_role)
async def secret(ctx):
    await ctx.send(f'You have accessed a secret command, {ctx.author.mention}!')

@secret.error
async def secret_error(ctx, error):
    await ctx.send(f'Not Manly Enough To Try it Bish')

from discord.ui import Button, View

@bot.command()
async def rps(ctx):
    """Play Rock-Paper-Scissors with buttons."""
    options = ["rock", "paper", "scissors"]

    class RPSView(View):
        def __init__(self, author):
            super().__init__(timeout=20)
            self.author = author

        async def interaction_check(self, interaction: discord.Interaction) -> bool:

            if interaction.user != self.author:
                await interaction.response.send_message("This is not your game!", ephemeral=True)
                return False
            return True

        @discord.ui.button(label="🪨 Rock", style=discord.ButtonStyle.primary)
        async def rock_button(self, interaction: discord.Interaction, button: Button):
            await self.process_choice(interaction, "rock")

        @discord.ui.button(label="📄 Paper", style=discord.ButtonStyle.success)
        async def paper_button(self, interaction: discord.Interaction, button: Button):
            await self.process_choice(interaction, "paper")

        @discord.ui.button(label="✂️ Scissors", style=discord.ButtonStyle.danger)
        async def scissors_button(self, interaction: discord.Interaction, button: Button):
            await self.process_choice(interaction, "scissors")

        async def process_choice(self, interaction, user_choice):
            bot_choice = random.choice(options)

            if user_choice == bot_choice:
                result = "It's a tie! 🤝"
            elif (
                (user_choice == "rock" and bot_choice == "scissors")
                or (user_choice == "paper" and bot_choice == "rock")
                or (user_choice == "scissors" and bot_choice == "paper")
            ):
                result = "You win! 🎉"
            else:
                result = "I win! 😎"

            await interaction.response.edit_message(
                content=f"🪨📄✂️ You chose **{user_choice}**. I chose **{bot_choice}**. {result}",
                view=None
            )

    await ctx.send("Choose your move:", view=RPSView(ctx.author))
    
@bot.command()
async def meme(ctx):
    try:
        response = requests.get("https://meme-api.com/gimme", timeout=10)
        response.raise_for_status()
        data = response.json()
        meme_url = data.get("url")
        title = data.get("title")
        post_link = data.get("postLink")
        if meme_url:
            await ctx.send(f"**{title}**\n{meme_url}\n<{post_link}>")
        else:
            await ctx.send("Couldn't fetch a meme right now.")
    except requests.RequestException:
        await ctx.send("Error: Unable to fetch meme. Please try again later.")
    except Exception as e:
        await ctx.send(f"Unexpected error: {e}")

import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

@bot.command()
async def gemini(ctx, *, prompt: str):

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)
        answer = response.text
        await ctx.send(answer)
    except Exception as e:
        await ctx.send(f"Error: {e}")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
