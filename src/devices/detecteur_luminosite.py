
import random
import json
import time
import os

import paho.mqtt.client as mqtt
from dotenv import load_dotenv

load_dotenv()

identifiant = "luminosite_01"

nom_utilisateur_mqtt = os.getenv("MQTT_USERNAME")
mot_de_passe_mqtt = os.getenv("MQTT_PASSWORD")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(nom_utilisateur_mqtt, mot_de_passe_mqtt)

client.connect("localhost", 1883, 60)
client.loop_start()

print("Detecteur de luminosite connecte au broker MQTT.")

try:
    while True:
        luminosite = random.randint(0, 1000)

        message = {
            "identifiant": identifiant,
            "luminosite": luminosite,
            "unite": "lux"
        }

        message_json = json.dumps(message)

        client.publish(
            "maison/capteurs/luminosite",
            message_json
        )

        print("Message envoye :", message_json)

        time.sleep(5)

except KeyboardInterrupt:
    print("\nArret du detecteur de luminosite.")

finally:
    client.loop_stop()
    client.disconnect()
