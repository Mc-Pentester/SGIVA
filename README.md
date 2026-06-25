# SGIVA - Système de Gestion Intégrée de la Vallée de l'Artibonite

Plateforme web intégrée pour la gestion des activités agricoles, humaines et infrastructurelles de la vallée de l'Artibonite par l'ODVA.

## 📋 Table des matières

- [Vue d'ensemble](#vue-densemble)
- [Fonctionnalités](#fonctionnalités)
- [Architecture technique](#architecture-technique)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Configuration](#configuration)
- [Modules](#modules)
- [Sécurité](#sécurité)
- [Développement](#développement)
- [Déploiement](#déploiement)

## 🎯 Vue d'ensemble

SGIVA est une plateforme de gestion intégrée qui permet à l'ODVA de:
- Digitaliser la gestion des ressources humaines et matérielles
- Suivre les activités agricoles et les projets en cours
- Gérer les infrastructures (canaux, stations de pompage, etc.)
- Rendre les données publiques accessibles et auditables
- Faciliter la communication interne via une messagerie sécurisée

## ✨ Fonctionnalités

### Module Ressources Humaines
- Gestion complète des employés (profils, contrats, formations)
- Système de pointage et présence
- Évaluations annuelles
- Génération automatique de documents (contrats, attestations)
- Exportation Excel et reporting RH

### Module Agriculture
- Calendrier des campagnes agricoles
- Suivi des activités (semis, récoltes, curage)
- Cartographie des zones cultivées
- Indicateurs de rendement
- Géolocalisation des parcelles

### Module Infrastructure
- Base de données des ouvrages (canaux, routes, stations)
- Historique de maintenance
- Alertes déclenchées par techniciens ou citoyens
- Carte interactive avec géolocalisation
- Rapports de maintenance

### Module Finance & Logistique
- Gestion budgétaire et des dépenses
- Suivi des livraisons de matériels
- Rapports financiers mensuels et annuels
- Tableaux de bord financiers
- Exportation de rapports

### Portail de Transparence Public
- Rapports consultables et téléchargeables
- Tableau de performance des projets
- Feedback communautaire
- Mécanisme de plaintes et suggestions
- Interface multilingue (FR/HT/EN)

### Messagerie Interne
- Communication entre utilisateurs internes
- Échanges privés ou par groupe/service
- NotificationsToast en temps réel
- Attachement de fichiers sécurisés
- Messages prioritaires pour urgences
- Chiffrement des messages

## 🏗️ Architecture technique

### Backend
- **Framework**: Django 5.0.7
- **API**: Django REST Framework
- **Base de données**: PostgreSQL avec PostGIS
- **Authentification**: Token-based avec support 2FA
- **WebSocket**: Django Channels pour messagerie temps réel
- **Sécurité**: Chiffrement, validation, journalisation

### Frontend
- **Framework**: React 18 avec TypeScript
- **Styling**: Tailwind CSS
- **Cartes**: Leaflet.js avec react-leaflet
- **Internationalisation**: react-i18next (FR/HT/EN)
- **État**: React Context + TanStack Query
- **Icônes**: Lucide React
- **Graphiques**: Recharts

## 📦 Prérequis

### Backend
- Python 3.10+
- PostgreSQL 14+ avec PostGIS
- Redis (pour WebSocket)
- pip

### Frontend
- Node.js 18+
- npm ou yarn

## 🚀 Installation

### Backend Setup

1. **Naviguer vers le dossier backend**
```bash
cd backend
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# ou
source venv/bin/activate  # Linux/Mac
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configurer les variables d'environnement**
```bash
cp .env.example .env
```

Éditez `.env` avec vos configurations:
```
DEBUG=True
SECRET_KEY=votre-clé-secrète
DATABASE_URL=postgresql://user:password@localhost:5432/sgiva
POSTGIS_VERSION=3.3
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000
MESSAGE_ENCRYPTION_KEY=votre-clé-de-chiffrement
REDIS_URL=redis://localhost:6379/0
```

5. **Créer et appliquer les migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Créer un superutilisateur**
```bash
python manage.py createsuperuser
```

7. **Démarrer le serveur de développement**
```bash
python manage.py runserver
```

### Frontend Setup

1. **Naviguer vers le dossier frontend**
```bash
cd frontend
```

2. **Installer les dépendances**
```bash
npm install
```

3. **Configurer les variables d'environnement**
```bash
cp .env.example .env
```

Éditez `.env`:
```
VITE_API_URL=http://localhost:8000/api
```

4. **Démarrer le serveur de développement**
```bash
npm run dev
```

## 🔧 Configuration

### Base de données PostgreSQL

```sql
CREATE DATABASE sgiva;
CREATE USER sgiva_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE sgiva TO sgiva_user;
```

Activer PostGIS:
```sql
\c sgiva
CREATE EXTENSION postgis;
```

### Redis pour WebSocket

Installer Redis et démarrer le serveur:
```bash
redis-server
```

### Démarrage du serveur WebSocket

Pour le support WebSocket en développement:
```bash
daphne config.asgi:application -b 0.0.0.0 -p 8001
```

## 📚 Modules

### Structure des modules backend

```
backend/
├── apps/
│   ├── users/          # Authentification et utilisateurs
│   ├── hr/             # Ressources Humaines
│   ├── agriculture/    # Agriculture
│   ├── infrastructure/ # Infrastructures
│   ├── finance/        # Finance & Logistique
│   ├── transparency/   # Portail public
│   └── messaging/      # Messagerie interne
└── config/             # Configuration Django
```

### Structure des modules frontend

```
frontend/
├── src/
│   ├── components/     # Composants réutilisables
│   ├── pages/          # Pages de l'application
│   ├── contexts/       # Contextes React
│   ├── lib/            # Utilitaires et API
│   ├── hooks/          # Hooks personnalisés
│   └── types/          # Types TypeScript
```

## 🔒 Sécurité

### Fonctionnalités de sécurité implémentées

- **Authentification**: Token-based avec support 2FA
- **Contrôle d'accès**: Rôles utilisateurs (admin, agent, RH, modérateur, public, technicien)
- **Chiffrement**: Messages chiffrés au repos et en transit
- **Validation**: Validation stricte des fichiers téléversés
- **Journalisation**: Audit log complet des actions
- **Protection**: CSRF, XSS, SQL injection prevention
- **RBAC**: Les agents de terrain n'ont pas accès aux données RH
- **Modération**: Modération obligatoire pour contenu public

### Politique d'accès

- **Admin**: Accès complet à tous les modules
- **RH**: Accès complet au module RH
- **Agent**: Accès limité à son propre profil et modules assignés
- **Technicien**: Accès aux infrastructures et maintenance
- **Modérateur**: Modération du contenu public
- **Public**: Accès au portail de transparence uniquement

## 🛠️ Développement

### Commandes backend utiles

```bash
# Créer des migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Ouvrir le shell Django
python manage.py shell

# Collecter les fichiers statiques
python manage.py collectstatic
```

### Commandes frontend utiles

```bash
# Démarrer le serveur de développement
npm run dev

# Construire pour la production
npm run build

# Prévisualiser la production
npm run preview
```

### API Endpoints

#### Authentification
- `POST /api/auth/register/` - Inscription
- `POST /api/auth/login/` - Connexion
- `POST /api/auth/logout/` - Déconnexion
- `GET /api/auth/profile/` - Profil utilisateur

#### Ressources Humaines
- `GET /api/hr/employees/` - Liste des employés
- `POST /api/hr/employees/` - Créer un employé
- `GET /api/hr/attendances/` - Pointages
- `GET /api/hr/evaluations/` - Évaluations

#### Agriculture
- `GET /api/agriculture/campaigns/` - Campagnes
- `GET /api/agriculture/activities/` - Activités
- `GET /api/agriculture/zones/` - Zones cultivées

#### Infrastructure
- `GET /api/infrastructure/infrastructures/` - Infrastructures
- `GET /api/infrastructure/alerts/` - Alertes
- `GET /api/infrastructure/maintenance/` - Maintenance

#### Finance
- `GET /api/finance/budgets/` - Budgets
- `GET /api/finance/expenses/` - Dépenses
- `GET /api/finance/reports/` - Rapports

#### Transparence
- `GET /api/transparency/projects/` - Projets publics
- `GET /api/transparency/reports/` - Rapports publics
- `POST /api/transparency/feedback/` - Feedback citoyen

#### Messagerie
- `GET /api/messaging/threads/` - Conversations
- `GET /api/messaging/messages/` - Messages
- `WS /ws/messages/` - WebSocket pour messages temps réel

## 🚢 Déploiement

### Backend (Production)

1. **Variables d'environnement de production**
```
DEBUG=False
ALLOWED_HOSTS=votre-domaine.com
SECURE_SSL_REDIRECT=True
```

2. **Base de données de production**
- Utiliser PostgreSQL avec PostGIS
- Configurer les backups automatiques

3. **Serveur d'application**
- Utiliser Gunicorn avec Daphne pour WebSocket
- Configurer Nginx comme reverse proxy

4. **Fichiers statiques**
- Collecter avec `python manage.py collectstatic`
- Servir avec Nginx ou CDN

### Frontend (Production)

1. **Construire l'application**
```bash
npm run build
```

2. **Déployer**
- Servir les fichiers statiques avec Nginx
- Ou déployer sur Vercel, Netlify, etc.

## 📝 Notes importantes

### Les erreurs TypeScript dans le frontend

Les erreurs TypeScript affichées dans l'IDE sont normales et seront résolues après l'installation des dépendances avec `npm install`. Elles sont dues à l'absence des packages npm dans l'environnement de développement.

### Configuration PostgreSQL

Assurez-vous que PostgreSQL et PostGIS sont correctement installés et configurés avant de lancer les migrations.

### Redis pour WebSocket

Redis est requis pour le fonctionnement de la messagerie en temps réel via WebSocket.

## 🤝 Contribution

Ce projet est développé pour l'ODVA. Pour toute contribution ou question, veuillez contacter l'équipe de développement.

## 📄 Licence

© 2024 ODVA - Tous droits réservés

## 📞 Support

Pour le support technique ou les questions, contactez l'équipe de développement de l'ODVA.
