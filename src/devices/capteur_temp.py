import random
import time
import json
import os
from datetime import datetime, timezone

import paho.mqtt.client as mqtt
from dotenv import load_dotenv

load_dotenv()

device_id = "temperature_01"

nom_utilisateur_mqtt = os.getenv("MQTT_USERNAME")
mot_de_passe_mqtt = os.getenv("MQTT_PASSWORD")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(nom_utilisateur_mqtt, mot_de_passe_mqtt)

client.connect("mosquitto", 1883, 60)
client.loop_start()

print("Capteur de temperature connecte au broker MQTT.")

try:
    while True:
        temperature = round(random.uniform(18, 35), 1)

        donnees = {
            "device_id": device_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "temperature": temperature,
            "unite": "C"
        }

        message = json.dumps(donnees)

        client.publish("maison/capteurs/temperature", message)

        print("Temperature publiee :", message)

        time.sleep(5)

except KeyboardInterrupt:
    print("\nArret du capteur.")

finally:
    client.loop_stop()
    client.disconnect()