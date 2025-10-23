# Contact Manager

Une application Django moderne pour gérer vos contacts personnels avec une interface responsive et des fonctionnalités avancées.

## 🚀 Fonctionnalités

- **CRUD Complet** : Créer, lire, modifier et supprimer des contacts
- **Authentification** : Système d'authentification sécurisé avec django-allauth
- **Interface Moderne** : Design responsive avec Tailwind CSS et Alpine.js
- **Recherche et Filtrage** : Recherche par nom, email et filtrage par catégorie
- **Gestion des Photos** : Upload et gestion des avatars de contacts
- **Déploiement AWS** : Configuration S3 + CloudFront avec GitHub Actions

## 🛠️ Stack Technique

- **Backend** : Django 4.2+
- **Frontend** : HTML5, Tailwind CSS, Alpine.js, HTMX
- **Base de données** : SQLite (développement) / PostgreSQL (production)
- **Stockage** : AWS S3 + CloudFront
- **Déploiement** : GitHub Actions + AWS

## 📦 Installation

### Prérequis

- Python 3.11+
- pip
- Git

### Installation locale

1. **Cloner le repository**
```bash
git clone https://github.com/votre-username/contactmanager.git
cd contactmanager
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configuration des variables d'environnement**
```bash
cp env.example .env
# Éditer le fichier .env avec vos valeurs
```

5. **Migrations de la base de données**
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

6. **Collecter les fichiers statiques**
```bash
python manage.py collectstatic
```

7. **Lancer le serveur de développement**
```bash
python manage.py runserver
```

L'application sera accessible sur http://localhost:8000

## 🔧 Configuration

### Variables d'environnement

Créez un fichier `.env` à la racine du projet :

```env
# Django Settings
SECRET_KEY=votre-secret-key-super-securise
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# AWS S3 Configuration (optionnel pour le développement)
USE_S3=False
AWS_ACCESS_KEY_ID=votre-access-key
AWS_SECRET_ACCESS_KEY=votre-secret-key
AWS_STORAGE_BUCKET_NAME=votre-bucket-name
AWS_S3_REGION_NAME=us-east-1
AWS_S3_CUSTOM_DOMAIN=votre-cloudfront-domain.cloudfront.net

# Email Configuration
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

### Configuration AWS (Production)

Pour le déploiement en production, consultez le [Guide de Déploiement](DEPLOYMENT.md).

## 📱 Utilisation

### Créer un compte

1. Allez sur `/accounts/signup/`
2. Remplissez le formulaire d'inscription
3. Vérifiez votre email (en développement, les emails s'affichent dans la console)

### Gérer vos contacts

1. **Ajouter un contact** : Cliquez sur "Nouveau Contact"
2. **Rechercher** : Utilisez la barre de recherche en haut
3. **Filtrer** : Sélectionnez une catégorie pour filtrer
4. **Modifier** : Cliquez sur les trois points d'un contact
5. **Supprimer** : Utilisez l'option de suppression

### Catégories de contacts

- 👨‍👩‍👧‍👦 **Famille** : Membres de la famille
- 👥 **Amis** : Amis et connaissances
- 💼 **Travail** : Collègues et contacts professionnels
- 📝 **Autre** : Autres contacts

## 🎨 Interface

### Design Responsive

- **Mobile First** : Interface optimisée pour mobile
- **Desktop** : Expérience complète sur ordinateur
- **Sidebar** : Navigation latérale sur desktop
- **Hamburger Menu** : Menu mobile sur petits écrans

### Technologies Frontend

- **Tailwind CSS** : Framework CSS utilitaire
- **Alpine.js** : Framework JavaScript léger
- **HTMX** : Interactions dynamiques
- **Font Awesome** : Icônes

## 🚀 Déploiement

### Déploiement Automatique

Le projet est configuré pour un déploiement automatique avec GitHub Actions :

1. **Push sur main** : Déclenche automatiquement le déploiement
2. **Tests** : Exécution des tests avant déploiement
3. **Build** : Collecte des fichiers statiques
4. **Deploy** : Upload vers AWS S3
5. **Cache** : Invalidation CloudFront

### Configuration GitHub Secrets

Ajoutez ces secrets dans votre repository GitHub :

- `SECRET_KEY` : Clé secrète Django
- `ALLOWED_HOSTS` : Domaines autorisés
- `AWS_ACCESS_KEY_ID` : Clé d'accès AWS
- `AWS_SECRET_ACCESS_KEY` : Clé secrète AWS
- `AWS_STORAGE_BUCKET_NAME` : Nom du bucket S3
- `AWS_S3_REGION_NAME` : Région AWS
- `AWS_S3_CUSTOM_DOMAIN` : Domaine CloudFront
- `CLOUDFRONT_DISTRIBUTION_ID` : ID de distribution CloudFront

## 🧪 Tests

```bash
# Exécuter tous les tests
python manage.py test

# Tests avec couverture
pip install coverage
coverage run --source='.' manage.py test
coverage report
coverage html
```

## 📁 Structure du Projet

```
contactmanager/
├── contactmanager/          # Configuration Django
│   ├── settings.py         # Paramètres
│   ├── urls.py            # URLs principales
│   └── storage_backends.py # Configuration S3
├── contacts/               # App contacts
│   ├── models.py          # Modèle Contact
│   ├── views.py           # Vues CRUD
│   ├── forms.py           # Formulaires
│   └── urls.py            # URLs contacts
├── users/                  # App utilisateurs
│   ├── views.py           # Vues profil
│   └── urls.py            # URLs utilisateurs
├── templates/             # Templates HTML
│   ├── base.html          # Template de base
│   ├── contacts/          # Templates contacts
│   ├── users/             # Templates utilisateurs
│   └── account/           # Templates allauth
├── .github/workflows/     # GitHub Actions
│   └── deploy.yml         # Workflow de déploiement
├── requirements.txt       # Dépendances Python
├── Procfile              # Configuration Heroku
├── runtime.txt           # Version Python
└── README.md            # Documentation
```

## 🤝 Contribution

1. Fork le projet
2. Créez une branche feature (`git checkout -b feature/AmazingFeature`)
3. Committez vos changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrez une Pull Request

## 📝 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 🆘 Support

Pour toute question ou problème :

1. Consultez la [documentation de déploiement](DEPLOYMENT.md)
2. Vérifiez les [issues GitHub](https://github.com/votre-username/contactmanager/issues)
3. Contactez l'équipe de développement

## 🙏 Remerciements

- [Django](https://djangoproject.com/) - Framework web Python
- [Tailwind CSS](https://tailwindcss.com/) - Framework CSS
- [Alpine.js](https://alpinejs.dev/) - Framework JavaScript
- [django-allauth](https://django-allauth.readthedocs.io/) - Authentification Django
- [AWS](https://aws.amazon.com/) - Services cloud

---

**Développé avec ❤️ en Django**
