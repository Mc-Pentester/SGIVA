# SGIVA Backend - Django REST API

Backend system for SGIVA (Système de Gestion Intégrée de la Vallée de l'Artibonite)

## Setup Instructions

1. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables in `.env`:
```
DEBUG=True
SECRET_KEY=your-secret-key
DATABASE_URL=postgresql://user:password@localhost:5432/sgiva
POSTGIS_VERSION=3.3
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Create superuser:
```bash
python manage.py createsuperuser
```

6. Run development server:
```bash
python manage.py runserver
```

## Project Structure

- `config/` - Main Django settings and configuration
- `apps/` - Django applications for each module
  - `users/` - Authentication and user management
  - `hr/` - Human Resources module
  - `agriculture/` - Agricultural activities
  - `infrastructure/` - Infrastructure management
  - `finance/` - Finance and logistics
  - `transparency/` - Public transparency portal
  - `messaging/` - Internal messaging system
- `media/` - Uploaded files (encrypted storage)
- `static/` - Static files

## Security Features

- Two-factor authentication (2FA)
- Role-based access control (RBAC)
- Encrypted file storage
- Activity logging
- CSRF and XSS protection
- SQL injection prevention
