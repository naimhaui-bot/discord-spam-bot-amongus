# Discord Spam Bot (ඞ) - Version User Install

Ce bot Discord permet d'envoyer le caractère "ඞ" (Among Us) 2000 fois en boucle via la commande `/spam`. Il supporte l'installation sur le profil utilisateur (**User Install**), ce qui permet de l'utiliser partout.

## Fonctionnalités
- `/spam` : Envoie 2000 fois le caractère ඞ, répété jusqu'à la limite de débit de Discord.
- `/reset` : Commande de réinitialisation.
- **User Install** : Peut être ajouté à votre compte pour être utilisé dans tous vos serveurs et DMs.

## Installation

1. **Prérequis** : Python 3.8+
2. **Installation des dépendances** :
   ```bash
   pip install -r requirements.txt
   ```
3. **Configuration** :
   - Le fichier `.env` doit contenir votre `DISCORD_TOKEN`.
4. **Lancement** :
   ```bash
   python bot.py
   ```

## Configuration User Install (Discord Developer Portal)
Pour que le bouton "Ajouter à mes applications" apparaisse :
1. Allez dans l'onglet **Installation** de votre application.
2. Cochez **User Install**.
3. Dans **Install Link**, choisissez "Discord Provided Link".
4. Dans **Default Install Settings**, ajoutez le scope `applications.commands`.
