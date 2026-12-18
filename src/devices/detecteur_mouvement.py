import random
import json
import time
import os
from datetime import datetime, timezone

import paho.mqtt.client as mqtt
from dotenv import load_dotenv

load_dotenv()

device_id = "mouvement_01"

nom_utilisateur_mqtt = os.getenv("MQTT_USERNAME")
mot_de_passe_mqtt = os.getenv("MQTT_PASSWORD")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(nom_utilisateur_mqtt, mot_de_passe_mqtt)

client.connect("mosquitto", 1883, 60)
client.loop_start()

print("Detecteur de mouvement connecte au broker MQTT.")

try:
    while True:
        mouvement_detecte = random.choice([True, False])

        message = {
            "device_id": device_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "mouvement_detecte": mouvement_detecte
        }

        message_json = json.dumps(message)

        client.publish("maison/capteurs/mouvement", message_json)

        print("Message envoye :", message_json)

        time.sleep(5)

except KeyboardInterrupt:
    print("\nArret du detecteur de mouvement.")

finally:
    client.loop_stop()
    client.disconnect()