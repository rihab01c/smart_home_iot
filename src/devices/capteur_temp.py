
import random
import time
import json
import os

import paho.mqtt.client as mqtt
from dotenv import load_dotenv


# Charger les variables du fichier .env
load_dotenv()

# Configuration MQTT
nom_utilisateur_mqtt = os.getenv("MQTT_USERNAME")
mot_de_passe_mqtt = os.getenv("MQTT_PASSWORD")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.username_pw_set(
    nom_utilisateur_mqtt,
    mot_de_passe_mqtt
)

# Connexion au broker MQTT
client.connect("localhost", 1883, 60)
client.loop_start()

print("Capteur de temperature connecte au broker MQTT.")

try:
    while True:
        # Generer une temperature aleatoire
        temperature = round(random.uniform(18, 35), 1)

        # Construire le message JSON
        donnees = {
            "device_id": "temperature_01",
            "temperature": temperature,
            "unite": "C"
        }

        # Publier la temperature
        message = json.dumps(donnees)

        client.publish(
            "maison/capteurs/temperature",
            message
        )

        print("Temperature publiee :", message)

        time.sleep(5)

except KeyboardInterrupt:
    print("\nArret du capteur.")

finally:
    client.loop_stop()
    client.disconnect()

