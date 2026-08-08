# Discord Spam Bot (ඞ)

Ce bot Discord permet d'envoyer le caractère "ඞ" (Among Us) 2000 fois en une seule commande `/spam`.

## Fonctionnalités
- `/spam` : Envoie 2000 fois le caractère ඞ.
- `/reset` : Commande de réinitialisation simple.

## Installation

1. **Prérequis** : Python 3.8+
2. **Installation des dépendances** :
   ```bash
   pip install -r requirements.txt
   ```
3. **Configuration** :
   - Créez un fichier `.env` à partir de `.env.example`.
   - Remplacez `votre_token_ici` par le token de votre bot obtenu sur le [Discord Developer Portal](https://discord.com/developers/applications).
4. **Lancement** :
   ```bash
   python bot.py
   ```

## Configuration sur Discord Developer Portal
1. Créez une application.
2. Allez dans l'onglet **Bot**, récupérez le Token.
3. Activez les **Privileged Gateway Intents** si nécessaire.
4. Invitez le bot sur votre serveur via l'onglet **OAuth2** -> **URL Generator** (sélectionnez `bot` et `applications.commands`).
