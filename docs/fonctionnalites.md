# Fonctionnalités du projet — Smart Home

## 1. Supervision des équipements

Le système permet de :
- Consulter la température intérieure de la maison.
- Consulter le niveau de luminosité.
- Consulter l'état du détecteur de mouvement.
- Consulter l'état de la porte (ouverte ou fermée).
- Consulter l'état de la lampe (allumée ou éteinte).
- Consulter l'état du chauffage (activé ou désactivé).

## 2. Commande manuelle des équipements

L'utilisateur peut :
- Allumer et éteindre la lampe depuis l'interface.
- Activer et désactiver le chauffage depuis l'interface.

## 3. Automatisation des équipements

Le système propose deux scénarios automatiques :

### Scénario 1 : Éclairage automatique

Lorsqu'un mouvement est détecté, le système allume automatiquement la lampe.

### Scénario 2 : Sécurité en mode absence

Lorsque le mode absence est activé et que la porte s'ouvre, le système déclenche une alerte.

## 4. Gestion des modes de fonctionnement

Le système propose deux modes :
- **Mode présence :** le système fonctionne en mode présence et ne déclenche pas l'alerte d'ouverture de porte réservée au mode absence.
- **Mode absence :** le système surveille l'ouverture de la porte et déclenche une alerte en cas d'ouverture.

## 5. Historique et enregistrement

Le système enregistre les informations dans la base de données MySQL :
- Les mesures des capteurs.
- Les commandes envoyées aux actionneurs.
- Les états des équipements.
- Les événements détectés.
- Les alertes déclenchées.

## 6. Interface utilisateur

L'interface Node-RED Dashboard 2.0 permet de :
- Visualiser les équipements et leurs états.
- Consulter les informations collectées par les capteurs.
- Envoyer des commandes manuelles.
- Consulter les alertes et les événements.