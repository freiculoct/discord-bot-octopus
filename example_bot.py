import discord
import logging
import random
import os
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("DISCORD_TOKEN")
if not token:
    raise RuntimeError("Falta la variable de entorno DISCORD_TOKEN")

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"We have logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith("$hello"):
        await message.channel.send("Hello, this is 'Los pulpitos' enjoy and get comfortable!")
    elif message.content.startswith("$who are you?"):
        await message.channel.send("""I'm Pulpito, from the octopus: 
        Octopus is the largest genus of octopuses, comprising about 100 species. These species are widespread throughout the world's oceans. Many species formerly placed in the genus Octopus are now assigned to other genera within the family.
        """) 
    elif message.content.startswith("$octopus!"):
        octopuses = ["Megaleldonidae", "Amphitretidae", "Bathypolypodidae", "Octopus consipadecieus",
                     "Argonautidae", "Tremoctopodidae", "Octopues variabilis", "Octopus minor", "Callistoctopus luteus",
                     "Octopus cyanea", "Amphioctopus fangsiao", "Amphioctopus aegina", "Amphioctopus neglectus", "Amphioctopus marginatus",
                     "Octopus vulgaris", "Octopus mimus", "Octopus bimaculatus", "Octopus bimaculoides"
                     ]
        randocto = random.choice(octopuses)
        await message.channel.send(randocto)
    elif message.content.startswith("$bye"):
        await message.channel.send("Bye")

client.run(token, log_handler=handler, root_logger=True)