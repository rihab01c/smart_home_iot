# Architecture générale — Smart Home

## 1. Présentation

Le projet Smart Home repose sur une architecture IoT en plusieurs couches. Il permet de simuler les équipements d'une maison intelligente, de collecter leurs données, de traiter les informations et de commander les actionneurs.

## 2. Les différentes couches

### 2.1. Couche objets IoT

Elle comprend les capteurs et les actionneurs virtuels :

- Capteur de température.
- Détecteur de mouvement.
- Capteur de porte.
- Lampe intelligente.
- Chauffage intelligent.

### 2.2. Couche passerelle Edge

Elle assure la collecte des données des objets, leur premier traitement local et le relais des commandes.

### 2.3. Couche communication

Elle assure l'échange des mesures et des commandes entre les objets, la passerelle et la plateforme.

### 2.4. Couche plateforme

Elle assure la validation des messages, le traitement des données et l'exécution des règles d'automatisation.

### 2.5. Couche stockage

Elle permet de conserver les mesures, les états des équipements, les commandes et les événements.

### 2.6. Couche application

Elle fournit une interface permettant de consulter les informations et de commander les équipements.

### 2.7. Couche déploiement

Elle permet de lancer et de relier les différents services à l'aide de Docker Compose.

## 3. Flux général des données

1. Les capteurs virtuels génèrent des mesures et des événements.
2. Les données sont collectées par la passerelle.
3. Les messages sont transmis à la plateforme à travers le protocole de communication.
4. La plateforme traite les données et applique les règles métier.
5. Les informations sont enregistrées dans la base de données.
6. Le dashboard affiche les informations à l'utilisateur.
7. Les commandes envoyées par l'utilisateur ou par les automatisations sont transmises aux actionneurs.
8. Les actionneurs exécutent les commandes et retournent leur état.