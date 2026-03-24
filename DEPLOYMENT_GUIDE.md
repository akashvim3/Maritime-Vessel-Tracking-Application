# Deployment Guide

This guide covers deploying the Maritime Vessel Tracking Application to production using Render (backend) and Vercel (frontend).

## Prerequisites

- GitHub account with repository access
- Render account (https://render.com)
- Vercel account (https://vercel.com)
- Domain names (optional, can use provided subdomains)

## Backend Deployment (Render)

### Step 1: Set Up PostgreSQL + PostGIS on Render

1. Go to Render Dashboard
2. Click "New +" → "PostgreSQL"
3. Configure:
   - **Name**: maritime-postgres
   - **Database**: maritime_db
   - **User**: postgres
   - **Region**: Choose closest region
   - **Plan**: Standard or higher (PostGIS needs more resources)
4. Note the connection string from environment variables

### Step 2: Set Up Redis on Render

1. Click "New +" → "Redis"
2. Configure:
   - **Name**: maritime-redis
   - **Region**: Same as PostgreSQL
   - **Plan**: Starter or Standard
3. Note the Redis URL

### Step 3: Enable PostGIS Extension

After PostgreSQL is created:

```bash
# Connect to the PostgreSQL instance
psql <your-connection-string>

# Enable PostGIS
CREATE EXTENSION postgis;
CREATE EXTENSION postgis_raster;
```

### Step 4: Deploy Backend Web Service

1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Configure:
   - **Name**: maritime-backend
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput`
   - **Start Command**: `daphne -b 0.0.0.0 -p 10000 maritime_project.asgi:application`
   - **Plan**: Standard or higher

4. Set Environment Variables:
   ```
   DEBUG=False
   SECRET_KEY=<generate-a-strong-secret-key>
   DATABASE_URL=<postgresql-connection-string>
   REDIS_URL=<redis-connection-string>
   ALLOWED_HOSTS=maritime-backend.onrender.com,yourdomain.com
   CORS_ALLOWED_ORIGINS=https://your-frontend-domain.com
   JWT_SECRET_KEY=<generate-another-secret-key>
   
   # API Keys (get from respective services)
   GOOGLE_GEMINI_API_KEY=<your-key>
   MAPBOX_TOKEN=<your-token>
   OPENWEATHER_API_KEY=<your-key>
   ```

5. Deploy

### Step 5: Deploy Celery Worker

1. Click "New +" → "Background Worker"
2. Configure:
   - **Name**: maritime-celery-worker
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `celery -A maritime_project worker -l info`
   - **Region**: Same as web service

3. Set same environment variables as web service
4. Deploy

### Step 6: Deploy Celery Beat

1. Click "New +" → "Background Worker"
2. Configure:
   - **Name**: maritime-celery-beat
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `celery -A maritime_project beat -l info --scheduler django_celery_beat.schedulers:DatabaseScheduler`

3. Set same environment variables
4. Deploy

### Step 7: Create Superuser

Once backend is deployed:

```bash
# Via Render web console
python manage.py createsuperuser
```

## Frontend Deployment (Vercel)

### Step 1: Prepare Frontend

1. Update `next.config.js` with production environment variables
2. Commit and push to GitHub

### Step 2: Deploy to Vercel

1. Go to Vercel Dashboard (https://vercel.com)
2. Click "New Project"
3. Import your GitHub repository
4. Configure:
   - **Framework**: Next.js
   - **Root Directory**: `frontend`

5. Set Environment Variables:
   ```
   NEXT_PUBLIC_API_URL=https://maritime-backend.onrender.com/api
   NEXT_PUBLIC_WS_URL=wss://maritime-backend.onrender.com
   NEXT_PUBLIC_MAPBOX_TOKEN=<your-token>
   ```

6. Deploy

### Step 3: Custom Domain (Optional)

1. In Vercel project settings → Domains
2. Add your custom domain
3. Configure DNS records as shown

## Post-Deployment Configuration

### Update CORS Settings

Update backend `CORS_ALLOWED_ORIGINS` with frontend URL:

```
CORS_ALLOWED_ORIGINS=https://your-frontend-url.com,https://www.your-frontend-url.com
```

### Database Backups

Set up automatic backups on Render:
1. Go to PostgreSQL instance
2. Settings → Backups
3. Enable backups

### SSL/TLS Certificates

Both Render and Vercel provide free SSL certificates automatically.

### Monitoring

#### Backend (Render)
- Dashboard shows logs and metrics
- Set up alerts for critical errors

#### Frontend (Vercel)
- Analytics available in dashboard
- Web vitals tracking

## Environment Variables Checklist

### Backend Required
- [ ] DEBUG=False
- [ ] SECRET_KEY (generate new for production)
- [ ] DATABASE_URL
- [ ] REDIS_URL
- [ ] JWT_SECRET_KEY
- [ ] ALLOWED_HOSTS
- [ ] CORS_ALLOWED_ORIGINS

### Backend Optional
- [ ] GOOGLE_GEMINI_API_KEY
- [ ] MAPBOX_TOKEN
- [ ] OPENWEATHER_API_KEY
- [ ] MARINELABS_API_KEY
- [ ] EMAIL_HOST_USER
- [ ] EMAIL_HOST_PASSWORD

### Frontend Required
- [ ] NEXT_PUBLIC_API_URL
- [ ] NEXT_PUBLIC_WS_URL

### Frontend Optional
- [ ] NEXT_PUBLIC_MAPBOX_TOKEN

## Health Checks

### Test Backend
```bash
curl https://maritime-backend.onrender.com/api/health/
```

### Test API Documentation
```
https://maritime-backend.onrender.com/api/schema/swagger/
```

## Troubleshooting

### PostgreSQL Connection Issues
- Verify DATABASE_URL format
- Check if PostGIS extension is enabled
- Ensure networking allows connections

### Redis Connection Issues
- Verify REDIS_URL format
- Check Render Redis service is running

### Celery Tasks Not Running
- Check Celery worker logs
- Verify REDIS_URL is correct
- Ensure database migrations are complete

### Frontend API Calls Fail
- Check CORS_ALLOWED_ORIGINS
- Verify NEXT_PUBLIC_API_URL is correct
- Check browser console for errors

### WebSocket Connection Issues
- Verify NEXT_PUBLIC_WS_URL
- Check backend WebSocket service
- Ensure Daphne is running

## Scaling

### Increase Backend Resources
1. Go to Render web service settings
2. Plan → Upgrade to higher tier
3. Restart service

### Database Scaling
1. Render PostgreSQL Settings → Plan
2. Upgrade to higher resource tier

### Redis Scaling
Similar process to PostgreSQL

## Security Recommendations

1. **Environment Variables**
   - Use strong SECRET_KEY and JWT_SECRET_KEY
   - Never commit .env files
   - Rotate keys periodically

2. **Database**
   - Enable PostgreSQL backups
   - Use strong database password
   - Restrict database access

3. **API Security**
   - Enable rate limiting
   - Validate all inputs
   - Use HTTPS only

4. **Monitoring**
   - Set up error tracking (Sentry)
   - Monitor logs regularly
   - Set up alerts for failures

## Rollback Procedure

### Backend
1. Go to Render deployment
2. Select previous deployment
3. Click "Redeploy"

### Frontend
1. Go to Vercel deployments
2. Select previous deployment
3. Click "Promote to Production"

## Further Customization

- Add custom domain
- Set up CI/CD pipeline
- Configure email notifications
- Add APM monitoring (New Relic, DataDog)
- Configure backup schedules
- Set up log aggregation

---

For additional help, refer to:
- Render Documentation: https://render.com/docs
- Vercel Documentation: https://vercel.com/docs
- Django Deployment: https://docs.djangoproject.com/en/stable/howto/deployment/
- Next.js Deployment: https://nextjs.org/docs/deployment

