
import random
import json
import time
import os

import paho.mqtt.client as mqtt
from dotenv import load_dotenv


# Charger les variables du fichier .env
load_dotenv()

# Identifiant du detecteur
identifiant = "mouvement_01"

# Configuration MQTT
nom_utilisateur_mqtt = os.getenv("MQTT_USERNAME")
mot_de_passe_mqtt = os.getenv("MQTT_PASSWORD")

client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)

client.username_pw_set(
    nom_utilisateur_mqtt,
    mot_de_passe_mqtt
)

# Connexion au broker MQTT
client.connect("localhost", 1883, 60)
client.loop_start()

print("Detecteur de mouvement connecte au broker MQTT.")

try:
    while True:
        mouvement_detecte = random.choice([True, False])

        message = {
            "identifiant": identifiant,
            "mouvement_detecte": mouvement_detecte
        }

        message_json = json.dumps(message)

        client.publish(
            "maison/capteurs/mouvement",
            message_json
        )

        print("Message envoye :", message_json)

        time.sleep(5)

except KeyboardInterrupt:
    print("\nArret du detecteur de mouvement.")

finally:
    client.loop_stop()
    client.disconnect()

