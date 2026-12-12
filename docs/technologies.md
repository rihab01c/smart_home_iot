# Technologies utilisées — Smart Home

## 1. Technologies de simulation IoT

| Technologie | Utilisation |
|---|---|
| Python | Développer les programmes de simulation des quatre capteurs et des deux actionneurs. |
| Paho MQTT | Permettre aux équipements IoT de communiquer avec le broker MQTT. |
| python-dotenv | Charger les variables de configuration depuis le fichier `.env`. |

## 2. Technologies de communication

| Technologie | Utilisation |
|---|---|
| MQTT | Assurer l'échange des données et des commandes entre les équipements et la plateforme. |
| Mosquitto | Jouer le rôle de broker MQTT pour recevoir et distribuer les messages. |

## 3. Plateforme de traitement et d'automatisation

| Technologie | Utilisation |
|---|---|
| Node-RED | Traiter les données reçues, gérer les règles métier et exécuter les scénarios d'automatisation. |

## 4. Interface utilisateur

| Technologie | Utilisation |
|---|---|
| Node-RED Dashboard 2.0 | Développer l'interface de supervision et de commande des équipements. |

## 5. Base de données

| Technologie | Utilisation |
|---|---|
| MySQL | Stocker les mesures, les états des équipements, les commandes et les événements. |

## 6. Déploiement et conteneurisation

| Technologie | Utilisation |
|---|---|
| Docker | Exécuter les services dans des conteneurs isolés. |
| Docker Compose | Configurer et lancer les services Mosquitto, Node-RED et MySQL. |

## 7. Configuration et sécurité

| Technologie | Utilisation |
|---|---|
| Fichier `.env` | Stocker les variables de configuration et les identifiants des services. |
| `.gitignore` | Exclure les fichiers sensibles et les fichiers temporaires du suivi Git. |
| Authentification MQTT | Contrôler l'accès au broker Mosquitto. |