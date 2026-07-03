# Artabase

Base de données sur les objets d'art de la table à la Renaissance, avec interface web de consultation.

Projet réalisé dans le cadre de la soutenance du Master 1 Humanités Numériques (UFR CESR, Université de Tours), pour appuyer les travaux de recherche en histoire de l'art d'une doctorante.

## Description

Artabase recense des objets d'art de la table (Renaissance) au sein d'une base de données relationnelle, consultable via une interface web. L'objectif est de fournir un outil de recherche structuré aux chercheurs en histoire de l'art.

## Stack technique

- **PostgreSQL** — base de données relationnelle
- **Python** — transformation et traitement des données
- **Django** — backend et interface web

## Mon rôle dans le projet

Ce projet a été réalisé en équipe de 4 étudiants. Ma contribution :

- Conception et création de la base de données PostgreSQL
- Transformation des données sources avec Python
- Intégration des données dans la base
- Configuration du backend Django

## Contexte académique

Master 1 Humanités Numériques — UFR CESR, Université de Tours (2025-2026)
Projet réalisé pour appuyer les travaux de recherche d'une doctorante en histoire de l'art.

## Installation (exemple type)

```bash
# Cloner le dépôt
https://github.com/dokanoukok-debug/Artabase.git
cd artabase

# Créer un environnement virtuel
python -m venv venv
source venv / bin / activate   # Linux / macOC
env \ Scripts \ activate       # Windows

# Installer les dépendances :
pip install -r requirements . txt

# puis appliquer les migrations
python manage.py migrate

#lancer le serveur :
python manage . py runserver
-> http :// localhost :8000


# Configurer la base PostgreSQL dans settings.py


# Lancer le serveur
python manage.py runserver
```

> Adaptez cette section selon la configuration réelle du projet (fichier `requirements.txt`, variables d'environnement, etc.)

## Auteurs

Projet collectif — 4 étudiants du Master 1 Humanités Numériques, Université de Tours.
