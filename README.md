# Heapdump Manager

## Objectif

Développer une application Python pour la gestion des fichiers « Heapdumps / Javacore » déposés automatiquement par FTP dans un répertoire structuré.

## Arborescence du répertoire

```
heapdump/
  └── Instance/
      └── Année/
          └── Mois/
              └── Jour/
                  └── fichiers
```
*Exemple :* `heapdump/BADR22/2025/05/20250514/`

## Fonctionnalités

- **Exploration** : Lister et explorer les fichiers du répertoire `heapdump` sans les ouvrir.
- **Taille totale** : Afficher la taille totale du répertoire `heapdump`.
- **Détails fichier** : Afficher les informations détaillées d’un fichier sélectionné :
  - Taille
  - Date de génération (extraite du nom du fichier)
  - Date de transfert (date de dernière modification)
- **Recherche** : Rechercher des fichiers entre deux dates (date début / date fin).
- **Nettoyage** : Supprimer des fichiers suite à une recherche par date.
- **Statistiques** :
  - Nombre de fichiers par instance
  - Par type (`heapdump` ou `javacore`)
  - Par date
- **Alerte avancée** : Envoi d’une alerte par mail pour les fichiers nouvellement déposés.

## Technologies

- Python
- Streamlit (interface web)
- Pandas, Plotly (analyse et visualisation)
- Watchdog (surveillance des fichiers)

## Installation

1. Cloner le dépôt.
2. Installer les dépendances :
   ```
   pip install -r requirements.txt
   ```

## Utilisation

Lancer l’application Streamlit :
```
streamlit run app.py
```

## Auteur

Projet proposé par la Douane, réalisé par Younes (stage encadré par Otmane).
