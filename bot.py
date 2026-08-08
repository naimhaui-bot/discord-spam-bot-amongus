import discord
from discord import app_commands
import os
from dotenv import load_dotenv

# Chargement des variables d'environnement
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

class SpamBot(discord.Client):
    def __init__(self):
        # Intents par défaut
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        # Synchronise les commandes slash avec Discord au démarrage
        await self.tree.sync()
        print(f"Connecté en tant que {self.user} et commandes synchronisées.")

client = SpamBot()

@client.tree.command(name="spam", description="Envoie le caractère ඞ 2000 fois (limite Discord)")
async def spam(interaction: discord.Interaction):
    # Le caractère ඞ (Among Us) répété 2000 fois
    spam_content = "ඞ" * 2000
    try:
        await interaction.response.send_message(spam_content)
    except Exception as e:
        await interaction.response.send_message(f"Erreur : {e}", ephemeral=True)

@client.tree.command(name="reset", description="Réinitialise l'état du bot")
async def reset(interaction: discord.Interaction):
    await interaction.response.send_message("Le bot a été réinitialisé.", ephemeral=True)

if __name__ == "__main__":
    if not TOKEN:
        print("Erreur : DISCORD_TOKEN non trouvé dans le fichier .env")
    else:
        client.run(TOKEN)
