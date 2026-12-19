# 🛠️ Mini-GLPI Pro - Application Web de Gestion des Incidents IT

Application web développée avec **Python (Flask)** et **SQLite** inspirée de l'outil ITSM **GLPI**, conçue pour faciliter la gestion des tickets de support technique et le diagnostic réseau.

## ✨ Fonctionnalités principales
- **Gestion complète des tickets (CRUD)** : Création, suivi, résolution et suppression des incidents.
- **Tableau de bord statistique** : Suivi en temps réel du nombre total de tickets, ouverts et résolus.
- **Classification IT** : Catégorisation par domaine (*Réseau, Matériel, Logiciel, Accès/Compte*) et gestion des priorités (*Basse, Moyenne, Haute*).
- **Diagnostic Réseau intégré (Ping)** : Test de connectivité directe vers une adresse IP ou un domaine depuis l'interface web.
- **Assistant de dépannage** : Suggestions automatiques de résolution basées sur le type d'incident.
- **Exportation des rapports** : Téléchargement de l'historique des tickets au format **CSV / Excel**.

## 🛠️ Technologies utilisées
- **Back-end** : Python 3, Flask
- **Base de données** : SQLite3
- **Front-end** : HTML5, CSS3

## 🚀 Installation et exécution
1. Installer Flask :
   ```bash
   pip install flask
   ```
2. Lancer l'application :
   ```bash
   python app.py
   ```
3. Ouvrir le navigateur sur : `http://127.0.0.1:5000`
