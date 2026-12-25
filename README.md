# Immo SCI

Socle de développement en français avec Django 5.2 LTS, Python 3.12 et SQLite.
Le projet contient une page d’accueil, une administration Django et une route de santé.
Aucune fonctionnalité métier de gestion de SCI n’est encore implémentée.

## Installation et démarrage

Avec Bash et Python 3.12 (module venv inclus), depuis la racine du dépôt, exécutez

```bash
bash scripts/setup.sh
source .venv/bin/activate
python manage.py runserver 127.0.0.1:8002
```

Le script installe les versions de requirements.txt, génère la clé locale si elle manque
et applique les migrations. Relancez-le après une mise à jour des dépendances ou des migrations.
La clé .dev-key et la base db.sqlite3 restent locales. Les réglages avec DEBUG activé
sont réservés au développement.

La page d’accueil est disponible sur / et la route /health/ renvoie
`{"status": "ok"}`. Pour utiliser /admin/, créez un compte local avec
`.venv/bin/python manage.py createsuperuser`.

## Vérifications

```bash
.venv/bin/python manage.py check
.venv/bin/python manage.py makemigrations --check --dry-run
.venv/bin/python manage.py test
curl -fsS http://127.0.0.1:8002/health/
```

La dernière commande nécessite que le serveur soit démarré.
