import json
import os
from datetime import datetime, timezone

import paho.mqtt.client as mqtt
from dotenv import load_dotenv

load_dotenv()

device_id = "chauffage_01"

nom_utilisateur_mqtt = os.getenv("MQTT_USERNAME")
mot_de_passe_mqtt = os.getenv("MQTT_PASSWORD")


def recevoir_commande(client, userdata, message):
    commande = message.payload.decode().strip().upper()

    if commande == "ON":
        etat = "allume"
        print("Chauffage allume.")

    elif commande == "OFF":
        etat = "eteint"
        print("Chauffage eteint.")

    else:
        print("Commande invalide.")
        return

    reponse = {
        "device_id": device_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "commande": commande,
        "etat": etat
    }

    print(json.dumps(reponse, indent=4))

    client.publish(
        "maison/etats/chauffage",
        json.dumps(reponse)
    )


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.username_pw_set(
    nom_utilisateur_mqtt,
    mot_de_passe_mqtt
)

client.on_message = recevoir_commande

client.connect("mosquitto", 1883, 60)
client.subscribe("maison/actionneurs/chauffage")

print("Chauffage connecte. En attente des commandes...")

try:
    client.loop_forever()

except KeyboardInterrupt:
    print("\nArret du chauffage.")

finally:
    client.disconnect()