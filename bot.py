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
        # Intents par défaut
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        # Synchronise les commandes slash globalement
        await self.tree.sync()
        print(f"Connecté en tant que {self.user} et commandes synchronisées.")

client = SpamBot()

# Définition des contextes pour permettre l'installation sur l'utilisateur (User Install)
# allowed_contexts: 0=Guild, 1=Bot DM, 2=Private Channel (Group DM)
# allowed_installs: 0=Guild Install, 1=User Install
@client.tree.command(
    name="spam", 
    description="Envoie le caractère ඞ plusieurs fois jusqu'à la limite",
)
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def spam(interaction: discord.Interaction):
    # Réponse initiale obligatoire pour une commande slash
    await interaction.response.send_message("Lancement du spam... ඞ", ephemeral=True)
    
    spam_content = "ඞ" * 2000
    
    # On envoie le message plusieurs fois
    # Discord a une limite de débit (rate limit). 
    # On essaie d'envoyer 20 messages, ce qui est généralement suffisant pour déclencher les protections ou remplir un chat.
    for i in range(20):
        try:
            # Utilisation du canal actuel
            await interaction.channel.send(spam_content)
            # Petit délai pour éviter d'être banni instantanément par Cloudflare, 
            # mais assez rapide pour "spammer"
            await asyncio.sleep(0.5) 
        except discord.errors.Forbidden:
            print("Erreur : Pas la permission d'envoyer des messages ici.")
            break
        except discord.errors.HTTPException as e:
            if e.status == 429: # Rate limit
                print("Limite de débit atteinte.")
                break
            else:
                print(f"Erreur HTTP : {e}")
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
