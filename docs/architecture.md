# Architecture générale — Smart Home

## 1. Présentation

Le projet Smart Home repose sur une architecture IoT composée de plusieurs couches. Il permet de simuler les équipements d'une maison intelligente, de collecter leurs données, de traiter les informations, de commander les actionneurs et de conserver l'historique des activités.

## 2. Les différentes couches

### 2.1. Couche objets IoT

Elle comprend les équipements virtuels simulés avec Python :

**Capteurs :**
- Capteur de température.
- Détecteur de mouvement.
- Détecteur de porte.
- Capteur de luminosité.

**Actionneurs :**
- Lampe intelligente.
- Chauffage intelligent.

### 2.2. Couche communication

Elle repose sur le protocole MQTT et le broker Mosquitto.

Elle assure :
- La transmission des mesures des capteurs.
- La réception des commandes destinées aux actionneurs.
- La transmission des états des équipements vers Node-RED.

### 2.3. Couche traitement et automatisation

Elle est assurée par Node-RED.

Elle permet :
- La réception et le traitement des messages MQTT.
- L'exécution des scénarios d'automatisation.
- La gestion des modes présence et absence.
- L'enregistrement des mesures, commandes, états et événements dans MySQL.

### 2.4. Couche stockage

Elle repose sur MySQL et permet de conserver les informations dans quatre tables :

- `mesures_capteurs` : mesures générées par les capteurs.
- `historique_commandes` : commandes envoyées aux actionneurs.
- `historique_etats` : états des actionneurs.
- `historique_evenements` : événements et alertes.

La persistance des données est assurée par un volume Docker.

### 2.5. Couche application

Elle est représentée par Node-RED Dashboard 2.0.

Elle permet à l'utilisateur :
- De consulter les mesures des capteurs.
- De visualiser les états des actionneurs.
- De commander la lampe et le chauffage.
- De consulter les informations de supervision.

### 2.6. Couche déploiement

Elle repose sur Docker Compose, qui permet de lancer et de relier les trois services principaux :

- Mosquitto.
- Node-RED.
- MySQL.

Les équipements simulés avec Python sont exécutés séparément dans des terminaux.

## 3. Flux général des données

1. Les capteurs virtuels génèrent des mesures.
2. Les scripts Python publient les messages au format JSON vers le broker Mosquitto via MQTT.
3. Node-RED reçoit les messages et traite les données.
4. Les mesures et les événements sont enregistrés dans MySQL.
5. Le Dashboard affiche les informations à l'utilisateur.
6. L'utilisateur ou les scénarios d'automatisation déclenchent des commandes.
7. Les commandes sont publiées via MQTT vers les actionneurs.
8. Les actionneurs exécutent les commandes et publient leurs nouveaux états.
9. Node-RED reçoit les états, les affiche sur le Dashboard et les enregistre dans MySQL.