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
    description="Envoie le caractère ඞ massivement",
)
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def spam(interaction: discord.Interaction):
    # Réponse initiale
    await interaction.response.send_message("ඞ Début du spam intensif... ඞ")
    
    spam_content = "ඞ" * 2000
    
    # On tente d'envoyer 100 messages (Discord limitera de toute façon)
    # On utilise interaction.followup pour la compatibilité User Install
    for i in range(100):
        try:
            await interaction.followup.send(content=spam_content)
            # Délai très court pour maximiser la vitesse avant le rate limit
            await asyncio.sleep(0.2) 
        except discord.errors.HTTPException as e:
            if e.status == 429:
                # Si on est rate-limited, on attend le temps demandé par Discord et on continue
                wait_time = e.retry_after if hasattr(e, 'retry_after') else 5
                print(f"Rate limit atteint, attente de {wait_time}s...")
                await asyncio.sleep(wait_time)
                continue
            elif e.status == 404:
                # L'interaction a expiré ou est invalide
                print("L'interaction a expiré.")
                break
            else:
                print(f"Erreur HTTP {e.status}: {e}")
                break
        except Exception as e:
            print(f"Erreur imprévue : {e}")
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
