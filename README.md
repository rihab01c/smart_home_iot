# Smart Home — Plateforme IoT

## 1. Présentation du projet

Smart Home est un mini-projet réalisé dans le cadre du module Cloud Computing et Internet des Objets (IoT).

Il consiste à concevoir et développer une plateforme de supervision et de commande d'une maison intelligente à travers des équipements IoT simulés.

Le système permet de surveiller les paramètres de la maison, de commander les équipements à distance, de mettre en œuvre des scénarios d'automatisation et d'enregistrer les données dans une base de données.

## 2. Objectifs

- Simuler des objets connectés à l'aide de Python.
- Assurer une communication bidirectionnelle entre les équipements et la plateforme.
- Utiliser le protocole MQTT pour l'échange des messages.
- Collecter et traiter les données des capteurs.
- Commander les actionneurs à distance.
- Stocker les mesures, les commandes, les états et les événements.
- Développer une interface de supervision et de commande.
- Mettre en œuvre des scénarios d'automatisation.
- Assurer la persistance des données.
- Déployer les services avec Docker Compose.

## 3. Équipements simulés

### Capteurs

- Capteur de température.
- Détecteur de mouvement.
- Détecteur de porte.
- Capteur de luminosité.

### Actionneurs

- Lampe intelligente.
- Chauffage intelligent.

## 4. Scénarios d'automatisation

### Scénario 1 : Détection de mouvement

Lorsqu'un mouvement est détecté, le système envoie automatiquement une commande pour allumer la lampe.

### Scénario 2 : Détection d'ouverture de porte en mode absence

Lorsque le mode absence est activé et que la porte s'ouvre, le système génère une alerte.

### Modes de fonctionnement

Le système dispose de deux modes :

- Mode présence.
- Mode absence.

## 5. Architecture du système

La plateforme repose sur les composants suivants :

- **Objets IoT :** capteurs et actionneurs simulés avec Python.
- **Communication :** protocole MQTT avec le broker Mosquitto.
- **Traitement et automatisation :** Node-RED.
- **Interface utilisateur :** Node-RED Dashboard 2.0.
- **Stockage :** base de données MySQL.
- **Conteneurisation :** Docker Compose.

## 6. Technologies utilisées

| Technologie | Rôle |
|---|---|
| Python | Simulation des capteurs et actionneurs |
| Paho MQTT | Communication MQTT avec Python |
| MQTT | Protocole de communication |
| Mosquitto | Broker MQTT |
| Node-RED | Traitement des messages et automatisation |
| Node-RED Dashboard 2.0 | Supervision et commande |
| MySQL | Stockage des données |
| Docker Compose | Déploiement des services |
| Fichier `.env` | Configuration des identifiants et secrets |

## 7. Organisation du projet

```text
smart_home_iot/
├── README.md
├── .env
├── .gitignore
├── docker-compose.yml
├── configuration_mqtt/
│   ├── mosquitto.conf
│   └── passwordfile
├── src/
│   └── devices/
│       ├── capteur_temp.py
│       ├── detecteur_mouvement.py
│       ├── detecteur_porte.py
│       ├── detecteur_luminosite.py
│       ├── lampe_intelligente.py
│       └── chauffage_intelligent.py
├── docs/
│   ├── equipement.md
│   ├── fonctionnalites.md
│   ├── technologies.md
│   └── architecture.md
├── database/
├── dashboard/
├── docker/
└── tests/
```

## 8. Base de données

La base de données MySQL contient quatre tables principales :

- `mesures_capteurs` : enregistrement des mesures des capteurs.
- `historique_commandes` : enregistrement des commandes envoyées aux actionneurs.
- `historique_etats` : enregistrement des changements d'état des actionneurs.
- `historique_evenements` : enregistrement des événements et des alertes.

La persistance des données est assurée par un volume Docker nommé.

## 9. Installation et lancement

### Prérequis

- Python 3.
- Docker Desktop.
- Docker Compose.
- Node-RED.

### Configuration

Configurer les variables d'environnement dans le fichier `.env` à la racine du projet.

Ne jamais publier ce fichier ni partager ses mots de passe.

### Lancement des services Docker

Depuis le dossier du projet :

```bash
docker compose up -d
```

Vérifier l'état des services :

```bash
docker compose ps
```

### Lancement des équipements simulés

Les scripts Python sont lancés séparément dans des terminaux :

```bash
python3 src/devices/capteur_temp.py
python3 src/devices/detecteur_mouvement.py
python3 src/devices/detecteur_porte.py
python3 src/devices/detecteur_luminosite.py
python3 src/devices/lampe_intelligente.py
python3 src/devices/chauffage_intelligent.py
```

### Accès à l'interface

- Node-RED : http://localhost:1880
- Dashboard : http://localhost:1880/dashboard/page1

## 10. Sécurité et gestion des erreurs

- Authentification MQTT.
- Identifiants et mots de passe stockés dans `.env`.
- Exclusion du fichier `.env` avec `.gitignore`.
- Gestion des commandes invalides sans arrêt du script Python.

## 11. Tests et validation

Les tests réalisés ont permis de vérifier :

- La communication MQTT entre les équipements et Node-RED.
- La réception des mesures des quatre capteurs.
- La commande des deux actionneurs.
- Le fonctionnement des deux scénarios d'automatisation.
- L'affichage des données sur le Dashboard.
- L'enregistrement des données dans MySQL.
- La persistance des données après redémarrage des conteneurs.
- Le lancement des services avec Docker Compose.
- La gestion d'une commande invalide sans arrêt du système.

## 12. État du projet

L'implémentation principale et les tests fonctionnels sont réalisés.

Les prochaines étapes concernent la finalisation de la documentation, du schéma d'architecture et du rapport technique.