# Guide de Déploiement - Contact Manager

Ce guide vous explique comment déployer l'application Contact Manager sur AWS avec S3 et CloudFront.

## Prérequis

- Compte AWS avec les permissions appropriées
- Compte GitHub
- Python 3.11+ installé localement
- Git installé

## Configuration AWS

### 1. Créer un bucket S3

```bash
# Créer le bucket
aws s3 mb s3://votre-bucket-name --region us-east-1

# Configurer les permissions
aws s3api put-bucket-cors --bucket votre-bucket-name --cors-configuration file://cors.json
```

### 2. Créer une distribution CloudFront

1. Connectez-vous à la console AWS CloudFront
2. Créez une nouvelle distribution
3. Configurez l'origine vers votre bucket S3
4. Notez l'ID de distribution généré

### 3. Créer un utilisateur IAM

1. Allez dans IAM > Utilisateurs
2. Créez un nouvel utilisateur avec les permissions suivantes :
   - `AmazonS3FullAccess`
   - `CloudFrontFullAccess`
3. Générez une clé d'accès et une clé secrète

## Configuration des Variables d'Environnement

### Variables locales (.env)

Créez un fichier `.env` à la racine du projet :

```env
# Django Settings
SECRET_KEY=votre-secret-key-super-securise
DEBUG=False
ALLOWED_HOSTS=votre-domaine.com,www.votre-domaine.com

# AWS S3 Configuration
USE_S3=True
AWS_ACCESS_KEY_ID=votre-access-key
AWS_SECRET_ACCESS_KEY=votre-secret-key
AWS_STORAGE_BUCKET_NAME=votre-bucket-name
AWS_S3_REGION_NAME=us-east-1
AWS_S3_CUSTOM_DOMAIN=votre-cloudfront-domain.cloudfront.net

# Email Configuration
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=votre-email@gmail.com
EMAIL_HOST_PASSWORD=votre-mot-de-passe-app
```

### Variables GitHub Secrets

Dans votre repository GitHub, allez dans Settings > Secrets and variables > Actions et ajoutez :

- `SECRET_KEY` : Votre clé secrète Django
- `ALLOWED_HOSTS` : Vos domaines autorisés
- `AWS_ACCESS_KEY_ID` : Votre clé d'accès AWS
- `AWS_SECRET_ACCESS_KEY` : Votre clé secrète AWS
- `AWS_STORAGE_BUCKET_NAME` : Nom de votre bucket S3
- `AWS_S3_REGION_NAME` : Région de votre bucket
- `AWS_S3_CUSTOM_DOMAIN` : Domaine CloudFront
- `CLOUDFRONT_DISTRIBUTION_ID` : ID de votre distribution CloudFront

## Installation et Configuration Locale

### 1. Cloner le repository

```bash
git clone https://github.com/votre-username/contactmanager.git
cd contactmanager
```

### 2. Créer un environnement virtuel

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configuration de la base de données

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 5. Collecter les fichiers statiques

```bash
python manage.py collectstatic
```

### 6. Lancer le serveur de développement

```bash
python manage.py runserver
```

## Déploiement Automatique

### 1. Configuration GitHub Actions

Le workflow GitHub Actions est déjà configuré dans `.github/workflows/deploy.yml`. Il se déclenche automatiquement à chaque push sur la branche `main`.

### 2. Déploiement manuel

```bash
# Ajouter les fichiers au git
git add .
git commit -m "Initial commit"
git push origin main
```

Le déploiement se fera automatiquement via GitHub Actions.

## Configuration CORS pour S3

Créez un fichier `cors.json` :

```json
{
    "CORSRules": [
        {
            "AllowedOrigins": ["*"],
            "AllowedMethods": ["GET", "HEAD"],
            "AllowedHeaders": ["*"],
            "MaxAgeSeconds": 3000
        }
    ]
}
```

## Configuration CloudFront

### 1. Comportements par défaut

- **Origine** : Votre bucket S3
- **Méthodes HTTP** : GET, HEAD, OPTIONS
- **Cache** : 24 heures pour les fichiers statiques
- **Headers** : Autoriser tous les headers

### 2. Comportements personnalisés

Pour les fichiers média :
- **Path Pattern** : `/media/*`
- **TTL** : 1 heure
- **Headers** : Autoriser `Authorization`

## Monitoring et Maintenance

### 1. Logs

Les logs sont disponibles dans :
- GitHub Actions : Onglet "Actions" de votre repository
- AWS CloudWatch : Logs de votre distribution CloudFront

### 2. Sauvegarde

```bash
# Sauvegarder la base de données
python manage.py dumpdata > backup.json

# Restaurer la base de données
python manage.py loaddata backup.json
```

### 3. Mise à jour

```bash
# Mettre à jour les dépendances
pip install -r requirements.txt --upgrade

# Appliquer les migrations
python manage.py migrate

# Redéployer
git add .
git commit -m "Update dependencies"
git push origin main
```

## Sécurité

### 1. Variables d'environnement

- Ne jamais commiter le fichier `.env`
- Utiliser des clés secrètes fortes
- Rotation régulière des clés AWS

### 2. Permissions S3

- Limiter l'accès aux buckets
- Utiliser des politiques IAM restrictives
- Activer le logging S3

### 3. HTTPS

- CloudFront force HTTPS par défaut
- Configurer des certificats SSL si nécessaire

## Dépannage

### Problèmes courants

1. **Erreur 403 sur les fichiers statiques**
   - Vérifier les permissions du bucket S3
   - Vérifier la configuration CORS

2. **Erreur de collectstatic**
   - Vérifier les variables d'environnement AWS
   - Vérifier les permissions IAM

3. **Erreur CloudFront**
   - Vérifier la configuration de l'origine
   - Vérifier les comportements de cache

### Commandes utiles

```bash
# Vérifier la configuration
python manage.py check --deploy

# Tester la collecte des fichiers statiques
python manage.py collectstatic --dry-run

# Vérifier les migrations
python manage.py showmigrations
```

## Support

Pour toute question ou problème :

1. Vérifiez les logs GitHub Actions
2. Consultez la documentation Django
3. Vérifiez la configuration AWS
4. Contactez l'équipe de développement

---

**Note** : Ce guide assume que vous avez une connaissance de base d'AWS, Django et Git. Pour des questions spécifiques, consultez la documentation officielle de chaque service.
