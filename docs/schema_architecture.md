
# Schéma d'architecture technique — Smart Home

## 1. Architecture globale

```mermaid
flowchart TB
    subgraph IOT["Couche objets IoT — Python"]
        CAP["4 capteurs simulés"]
        ACT["2 actionneurs simulés"]
    end

    subgraph COMM["Couche communication"]
        MQTT["Mosquitto — Broker MQTT"]
    end

    subgraph TRAIT["Couche traitement"]
        NR["Node-RED"]
        AUTO["Scénarios d'automatisation"]
    end

    subgraph APP["Couche application"]
        DASH["Node-RED Dashboard 2.0"]
    end

    subgraph DATA["Couche stockage"]
        DB[("MySQL")]
        T1["mesures_capteurs"]
        T2["historique_commandes"]
        T3["historique_etats"]
        T4["historique_evenements"]
    end

    CAP -->|"Mesures JSON / MQTT"| MQTT
    MQTT -->|"Données des capteurs"| NR
    NR --> AUTO
    AUTO -->|"Commandes MQTT"| MQTT
    MQTT -->|"Commandes ON / OFF"| ACT
    ACT -->|"États JSON / MQTT"| MQTT
    MQTT -->|"États des équipements"| NR

    NR <-->|"Supervision et commandes"| DASH
    NR -->|"Enregistrement des données"| DB
    DB --- T1
    DB --- T2
    DB --- T3
    DB --- T4

    DOCKER["Docker Compose : Mosquitto + Node-RED + MySQL"]
    DOCKER -.-> MQTT
    DOCKER -.-> NR
    DOCKER -.-> DB
```

## 2. Description

Les équipements simulés avec Python communiquent avec le broker Mosquitto à travers MQTT. Node-RED traite les messages, exécute les automatisations et assure la communication avec MySQL et le Dashboard.

MySQL conserve les mesures, les commandes, les états et les événements. Docker Compose assure le déploiement des trois services principaux.
