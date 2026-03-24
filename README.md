# Maritime Vessel Tracking Application

A comprehensive full-stack web application for real-time maritime vessel tracking, management, and analytics.

## 🎯 Features

### Core Functionality
- **Live Vessel Tracking**: Real-time AIS data integration with position updates
- **Interactive Map**: Mapbox/Leaflet integration with vessel clustering and route history
- **Smart Alerts**: Geo-fencing, ETA delays, collision risk detection
- **Analytics Dashboard**: Traffic analysis, trends, and predictive insights
- **AI Chatbot**: Natural language vessel search and information retrieval
- **User Authentication**: JWT-based authentication with role-based access control
- **Real-time Notifications**: WebSocket-based instant alerts and updates
- **Notification Management**: In-app, email, and optional push notifications

### Advanced Features
- **Background Tasks**: Celery-based ETA prediction and anomaly detection
- **Geo-spatial Queries**: PostGIS for advanced location-based queries
- **API Documentation**: Swagger/OpenAPI documentation
- **Multi-language Support**: Internationalization ready
- **Dark/Light Mode**: Theme switching support
- **Responsive Design**: Mobile-first approach with Tailwind CSS

## 🛠️ Tech Stack

### Backend
- **Framework**: Django 4.2 + Django REST Framework
- **Database**: PostgreSQL with PostGIS extension
- **Caching/Queue**: Redis
- **Real-time**: Django Channels + WebSockets
- **Background Tasks**: Celery + Celery Beat
- **Authentication**: SimpleJWT
- **API Documentation**: drf-spectacular (Swagger/OpenAPI)
- **AI Integration**: Google Gemini API

### Frontend
- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **State Management**: Zustand
- **HTTP Client**: Axios
- **Real-time**: Socket.io
- **Maps**: Mapbox GL / Leaflet
- **Charts**: Recharts
- **Animations**: Framer Motion
- **UI Components**: Lucide React icons

### Deployment
- **Backend**: Render (PostgreSQL, Redis)
- **Frontend**: Vercel
- **Containerization**: Docker & Docker Compose
- **CI/CD**: GitHub Actions (optional)

## 📋 Prerequisites

- Python 3.9+
- Node.js 18+
- PostgreSQL 12+ with PostGIS
- Redis 6+
- Docker & Docker Compose (optional)

## 🚀 Quick Start

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver

# In another terminal, run Celery worker
celery -A maritime_project worker -l info

# In another terminal, run Celery Beat
celery -A maritime_project beat -l info
```

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Set up environment variables
cp .env.example .env.local

# Run development server
npm run dev
```

### Docker Setup

```bash
# Build and run with Docker Compose
docker-compose up -d

# Run migrations in Docker
docker-compose exec backend python manage.py migrate

# Create superuser in Docker
docker-compose exec backend python manage.py createsuperuser
```

## 📊 Project Structure

```
Maritime-application/
├── backend/
│   ├── maritime_project/        # Main Django project
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   ├── core/                    # Core app (chat, logs)
│   ├── vessels/                 # Vessel management
│   ├── alerts/                  # Alert system
│   ├── notifications/           # Notification system
│   ├── users/                   # User management
│   ├── manage.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── app/                 # Next.js app router
│   │   ├── components/          # React components
│   │   ├── hooks/               # Custom React hooks
│   │   ├── services/            # API & WebSocket services
│   │   ├── store/               # Zustand stores
│   │   ├── types/               # TypeScript types
│   │   └── styles/              # Global styles
│   ├── public/                  # Static assets
│   ├── package.json
│   ├── tsconfig.json
│   └── Dockerfile
├── docker-compose.yml
├── BACKEND_SETUP.md
└── README.md
```

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout
- `GET /api/auth/profile/` - Get user profile
- `POST /api/auth/refresh/` - Refresh JWT token

### Vessels
- `GET /api/vessels/` - List all vessels
- `POST /api/vessels/` - Create vessel
- `GET /api/vessels/{id}/` - Get vessel details
- `PATCH /api/vessels/{id}/` - Update vessel
- `GET /api/vessels/{id}/route_history/` - Get route history
- `GET /api/vessels/active_vessels/` - Get active vessels
- `GET /api/vessels/search_by_location/` - Search by location

### Alerts
- `GET /api/alerts/alerts/` - List alerts
- `POST /api/alerts/alerts/` - Create alert
- `GET /api/alerts/alerts/{id}/` - Get alert details
- `POST /api/alerts/alerts/{id}/acknowledge/` - Acknowledge alert
- `POST /api/alerts/alerts/{id}/resolve/` - Resolve alert
- `GET /api/alerts/geo-fences/` - Get geo-fences
- `POST /api/alerts/geo-fences/` - Create geo-fence

### Notifications
- `GET /api/notifications/` - List notifications
- `POST /api/notifications/{id}/mark_as_read/` - Mark as read
- `POST /api/notifications/mark_all_as_read/` - Mark all as read
- `DELETE /api/notifications/{id}/` - Delete notification
- `GET /api/notifications/unread_count/` - Get unread count

### Chat
- `GET /api/chat/` - Get chat history
- `POST /api/chat/create/` - Send chat message

## 🔐 Authentication

The application uses JWT (JSON Web Token) for authentication:

1. User logs in with username/password
2. Server returns `access_token` and `refresh_token`
3. Frontend stores tokens in localStorage
4. All API requests include `Authorization: Bearer <access_token>` header
5. When token expires, use `refresh_token` to get new access token

## 📡 WebSocket Events

### Vessel Updates
- `subscribe_vessel` - Subscribe to vessel updates
- `unsubscribe_vessel` - Unsubscribe from vessel
- `vessel_update` - Receive vessel position updates

### Notifications
- `notification_created` - New notification received
- `notification_count` - Unread notification count
- `mark_read` - Mark notification as read
- `mark_all_read` - Mark all as read

## 🧪 Testing

### Backend Tests
```bash
pytest
pytest --cov  # With coverage
```

### Frontend Tests
```bash
npm test
npm test -- --watch
```

## 📦 Deployment

### Deploy Backend to Render

1. Push code to GitHub
2. Create new Render service
3. Connect GitHub repository
4. Set environment variables
5. Deploy

### Deploy Frontend to Vercel

1. Push code to GitHub
2. Import project in Vercel
3. Set environment variables
4. Deploy

## 📚 API Documentation

Once the backend is running, view API documentation at:
- Swagger UI: `http://localhost:8000/api/schema/swagger/`
- ReDoc: `http://localhost:8000/api/schema/redoc/`

## 🔧 Configuration

### Environment Variables

See `.env.example` files in both `backend/` and `frontend/` directories.

Key variables:
- `DEBUG` - Django debug mode
- `SECRET_KEY` - Django secret key
- `DATABASE_URL` - PostgreSQL connection string
- `REDIS_URL` - Redis connection string
- `GOOGLE_GEMINI_API_KEY` - For AI chatbot
- `MAPBOX_TOKEN` - For interactive maps
- `NEXT_PUBLIC_API_URL` - Frontend API endpoint

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📞 Support

For issues and questions, please create an issue in the GitHub repository.

## 🎯 Roadmap

- [ ] Mobile app (React Native)
- [ ] Advanced ML models for ETA prediction
- [ ] Integration with more AIS providers
- [ ] GraphQL API option
- [ ] Kubernetes deployment configs
- [ ] Multi-language support
- [ ] Advanced reporting features
- [ ] Integration with shipping management systems

---

**Made with ⚓ for the maritime industry**

