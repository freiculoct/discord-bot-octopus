# OCTOPUS Discord Bot

Bot sencillo en Python con `discord.py` que responde comandos sobre pulpos.

## Requisitos

* Python 3.10+
* Token de bot en Discord Developer Portal con **Message Content Intent** activado

## Instalación y ejecución

1. Crea y activa un entorno virtual:

   ```bash
   python -m venv bot-env
   # Windows:
   .\bot-env\Scripts\activate
   # Linux / macOS:
   source bot-env/bin/activate
   ```

2. Instala dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. Crea un archivo `.env` en la raíz:

   ```env
   DISCORD_TOKEN=tu_token_aqui
   ```

4. Ejecuta el bot:

   ```bash
   python example_bot.py
   ```

## Comandos

* `$hello`
* `$who are you?`
* `$octopus!`
* `$bye`