import discord
from discord import app_commands
import os
import asyncio
from dotenv import load_dotenv

# Chargement des variables d'environnement
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

class SpamBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()
        print(f"Connecté en tant que {self.user} et commandes synchronisées.")

client = SpamBot()

@client.tree.command(
    name="spam", 
    description="Envoie le caractère ඞ plusieurs fois via des réponses d'interaction",
)
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def spam(interaction: discord.Interaction):
    # Réponse initiale (obligatoire)
    await interaction.response.send_message("ඞ Spam en cours... ඞ")
    
    spam_content = "ඞ" * 2000
    
    # Pour les applications "User Install", interaction.channel.send échoue souvent 
    # si le bot n'est pas sur le serveur. On utilise interaction.followup.send 
    # qui utilise le jeton de l'interaction elle-même.
    for i in range(20): # Discord limite le nombre de followups, 20 est un bon compromis
        try:
            await interaction.followup.send(content=spam_content)
            await asyncio.sleep(0.5) 
        except discord.errors.HTTPException as e:
            if e.status == 429:
                await asyncio.sleep(e.retry_after)
                continue
            break
        except Exception as e:
            print(f"Erreur followup: {e}")
            break

@client.tree.command(name="reset", description="Réinitialise l'état du bot")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def reset(interaction: discord.Interaction):
    await interaction.response.send_message("Le bot a été réinitialisé.", ephemeral=True)

if __name__ == "__main__":
    if not TOKEN:
        print("Erreur : DISCORD_TOKEN non trouvé.")
    else:
        client.run(TOKEN)
