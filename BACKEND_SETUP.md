# Maritime Vessel Tracking Application - Backend Setup Guide

## Prerequisites
- Python 3.9+
- PostgreSQL 12+ with PostGIS extension
- Redis 6+
- pip and virtualenv

## Installation Steps

### 1. Create Virtual Environment
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Database Setup (PostgreSQL + PostGIS)
```bash
# Create database
createdb maritime_db

# Enable PostGIS extension
psql -d maritime_db -c "CREATE EXTENSION postgis;"
psql -d maritime_db -c "CREATE EXTENSION postgis_raster;"
```

### 4. Environment Configuration
Create `.env` file:
```
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://username:password@localhost:5432/maritime_db
REDIS_URL=redis://localhost:6379/0
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000

# External APIs
MARINELABS_API_KEY=your-api-key
MAPBOX_TOKEN=your-mapbox-token
GOOGLE_GEMINI_API_KEY=your-gemini-api-key
OPENWEATHER_API_KEY=your-weather-api-key

# Email Configuration
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-email-password

# JWT
JWT_SECRET_KEY=your-jwt-secret-key
JWT_EXPIRATION_DELTA=3600

# OAuth
GOOGLE_OAUTH_CLIENT_ID=your-client-id
GOOGLE_OAUTH_CLIENT_SECRET=your-client-secret
```

### 5. Database Migrations
```bash
python manage.py migrate
```

### 6. Create Superuser
```bash
python manage.py createsuperuser
```

### 7. Run Development Server
```bash
python manage.py runserver
```

### 8. Run Celery Worker (in separate terminal)
```bash
celery -A maritime_project worker -l info
```

### 9. Run Celery Beat (for scheduled tasks)
```bash
celery -A maritime_project beat -l info
```

## API Documentation
API documentation will be available at: `http://localhost:8000/api/schema/swagger/`

