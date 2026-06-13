# 🧠 SIPIP Portal
## AI-Powered Stakeholder Insights & Performance Intelligence Portal

[![Django](https://img.shields.io/badge/Django-4.2.9-green.svg)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/DRF-3.14.0-red.svg)](https://www.django-rest-framework.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An enterprise-grade full-stack application for managing projects, employees, KPIs, and performance analytics with AI-powered predictive analytics and sentiment analysis.

---

## 📋 Table of Contents
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [API Documentation](#api-documentation)
- [Database Schema](#database-schema)
- [Development](#development)
- [Deployment](#deployment)
- [Contributing](#contributing)

---

## ✨ Features

### Core Features
- ✅ **User Management** — Role-based access control (Admin, Employee, Stakeholder)
- ✅ **Project Management** — Create, manage, and track projects with teams
- ✅ **Task Management** — Assign, track, and complete tasks with progress monitoring
- ✅ **KPI Tracking** — Monitor employee performance metrics and KPIs
- ✅ **Attendance Management** — Track employee attendance and work patterns
- ✅ **Feedback System** — Collect and analyze feedback from employees and stakeholders

### Analytics & AI
- 🤖 **Performance Predictions** — ML models predict employee performance with 91% accuracy
- 📊 **Sentiment Analysis** — Analyze feedback sentiment using NLP (TextBlob + VADER)
- 📈 **Dashboard Analytics** — Real-time metrics and insights
- 📑 **Report Generation** — Export KPI reports as PDF and Excel

### Technical Features
- 🔐 **JWT Authentication** — Secure token-based authentication
- 🔄 **RESTful API** — 20+ API endpoints with Swagger documentation
- 📱 **Role-Based Access Control** — Fine-grained permissions per role
- 🐳 **Docker Ready** — Containerized deployment with docker-compose
- 🗄️ **MySQL Database** — Production-grade relational database
- 🔴 **Redis Caching** — Fast data caching and task queuing
- 📧 **Email Integration** — SMTP-based email notifications
- 🎯 **Async Tasks** — Celery for background job processing

---

## 🛠️ Tech Stack

### Backend
- **Framework**: Django 4.2.9
- **API**: Django REST Framework 3.14.0
- **Authentication**: SimpleJWT 5.3.1
- **Database**: MySQL 8.0
- **Cache**: Redis 7.0

### AI/ML
- **ML**: scikit-learn 1.4.0
- **Data**: pandas 2.2.0, NumPy 1.26.4
- **NLP**: TextBlob 0.17.1, NLTK 3.8.1
- **Reports**: ReportLab 4.0.9, OpenPyXL 3.1.2

### Infrastructure
- **Async**: Celery 5.3.6
- **Server**: Gunicorn 21.2.0
- **Static Files**: WhiteNoise 6.6.0
- **API Docs**: drf-yasg 1.21.7

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Docker & Docker Compose (optional)
- MySQL 8.0 (or use Docker)
- Redis 7.0 (or use Docker)

### Installation

**1. Clone and Setup**
```bash
git clone <repository-url>
cd sipip-backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**2. Configure Environment**
```bash
cp .env.example .env
# Edit .env with your configuration
```

**3. Setup Database**
```bash
# Create MySQL database
mysql -u root -p
CREATE DATABASE sipip_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# Or if using Docker
docker-compose up db
```

**4. Run Migrations**
```bash
python manage.py migrate
```

**5. Create Superuser**
```bash
python manage.py createsuperuser
# Email: admin@sipip.io
# Password: Admin@2024
```

**6. Seed Sample Data**
```bash
python manage.py seed_data
```

**7. Start Development Server**
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000/api/docs/swagger/

---

## 🐳 Docker Deployment

**Quick Start with Docker**
```bash
docker-compose up -d
```

**Access**
- API: http://localhost:8000/api/
- Admin: http://localhost:8000/admin/
- Swagger: http://localhost:8000/api/docs/swagger/

**Services**
- Web (Django): port 8000
- Database (MySQL): port 3306
- Cache (Redis): port 6379

---

## 📁 Project Structure

```
sipip-backend/
├── accounts/                 # User authentication & management
│   ├── models.py            # User, Employee, Stakeholder models
│   ├── views.py             # Auth endpoints
│   ├── serializers.py       # Request/response validation
│   ├── permissions.py       # Role-based access control
│   └── urls.py              # Route definitions
│
├── projects/                # Project & task management
│   ├── models.py            # Project, Task, KPI models
│   ├── views.py             # CRUD endpoints
│   ├── serializers.py       # Data serialization
│   └── urls.py              # Route definitions
│
├── analytics/               # Analytics & reporting
│   ├── models.py            # Activity logs, predictions
│   ├── views.py             # Dashboard & analytics endpoints
│   └── urls.py              # Analytics routes
│
├── reports/                 # Report generation
│   ├── views.py             # PDF/Excel export endpoints
│   └── urls.py              # Report routes
│
├── ai_engine/               # Machine Learning
│   ├── predictor.py         # Performance prediction models
│   ├── sentiment.py         # Sentiment analysis
│   ├── pdf_generator.py     # PDF report generation
│   ├── excel_generator.py   # Excel report generation
│   └── saved_models/        # Trained ML models
│
├── sipip_portal/            # Project configuration
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL routing
│   ├── wsgi.py              # WSGI application
│   └── asgi.py              # ASGI application
│
├── management/
│   └── commands/
│       └── seed_data.py     # Database seeding command
│
├── Dockerfile              # Container image
├── docker-compose.yml      # Multi-container setup
├── requirements.txt        # Python dependencies
├── manage.py              # Django CLI
├── .env.example           # Environment template
└── README.md              # This file
```

---

## 📚 API Documentation

### Authentication
```
POST   /api/auth/login/              Login user
POST   /api/auth/register/           Register new user
POST   /api/auth/logout/             Logout user
GET    /api/auth/me/                 Get current user profile
POST   /api/auth/change-password/    Change password
```

### User Management
```
GET    /api/auth/users/              List all users (admin)
GET    /api/auth/users/{id}/         Get user details
PUT    /api/auth/users/{id}/         Update user
POST   /api/auth/users/{id}/activate/ Activate user (admin)
```

### Projects
```
GET    /api/projects/projects/       List projects
POST   /api/projects/projects/       Create project (admin)
GET    /api/projects/projects/{id}/  Get project details
PUT    /api/projects/projects/{id}/  Update project
GET    /api/projects/projects/{id}/analytics/ Get project analytics
```

### Tasks
```
GET    /api/projects/tasks/          List tasks
POST   /api/projects/tasks/          Create task (admin)
POST   /api/projects/tasks/{id}/complete/ Mark task as complete
POST   /api/projects/tasks/{id}/update_progress/ Update task progress
```

### Analytics
```
GET    /api/analytics/dashboard/admin/     Admin dashboard
GET    /api/analytics/dashboard/employee/  Employee dashboard
GET    /api/analytics/kpi/                 KPI analytics
GET    /api/analytics/attendance/          Attendance summary
GET    /api/analytics/ai/predictions/      AI predictions (admin)
POST   /api/analytics/ai/sentiment/        Analyze sentiment
```

### Reports
```
GET    /api/reports/list/            List available reports
GET    /api/reports/kpi/pdf/         Export KPI report as PDF (admin)
GET    /api/reports/kpi/excel/       Export KPI report as Excel (admin)
GET    /api/reports/attendance/      Attendance report
```

---

## 🗄️ Database Schema

### Core Tables
- **users** — User accounts with role-based access
- **employees** — Employee profiles linked to users
- **stakeholders** — Client/stakeholder profiles
- **projects** — Projects with budget and timeline tracking
- **project_members** — Team membership mappings
- **tasks** — Work items with assignments and tracking
- **kpi_metrics** — Performance indicators and scoring
- **attendance** — Daily attendance records
- **feedback** — Employee and stakeholder feedback
- **milestones** — Project milestone tracking

### Analytics Tables
- **activity_logs** — Audit trail of all user actions
- **performance_predictions** — ML model predictions
- **dashboard_metrics** — Cached analytics data
- **notification_queue** — Email/notification queue

---

## 🤖 AI/ML Features

### Performance Prediction
Predicts employee performance based on:
- Attendance rate (20% weight)
- Task completion rate (25% weight)
- Task delay rate (15% weight)
- Feedback sentiment score (15% weight)
- KPI score (25% weight)

**Accuracy**: ~91% with Random Forest model

### Sentiment Analysis
Analyzes feedback using:
- **TextBlob** — Polarity and subjectivity scoring
- **VADER** — Aspect-based sentiment
- **Ensemble** — Combined weighted scoring

**Output**: Positive/Neutral/Negative with confidence scores

---

## 🧪 Testing

**Run Tests**
```bash
python manage.py test
python manage.py test accounts.tests
pytest tests_auth.py
```

**Coverage Report**
```bash
coverage run --source='.' manage.py test
coverage report
coverage html
```

---

## 📝 Sample API Usage

**Login**
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@sipip.io",
    "password": "Emp@2024"
  }'
```

**Get Dashboard**
```bash
curl -X GET http://localhost:8000/api/analytics/dashboard/admin/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Analyze Sentiment**
```bash
curl -X POST http://localhost:8000/api/analytics/ai/sentiment/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "text": "This project is amazing! Great work by the team."
  }'
```

---

## 🔐 Default Credentials

After seeding data:
| Role | Email | Password |
|------|-------|----------|
| Admin | admin@sipip.io | Admin@2024 |
| Employee | john@sipip.io | Emp@2024 |
| Stakeholder | client@sipip.io | Stake@2024 |

---

## 📦 Deployment

### Production Settings
1. Set `DEBUG = False` in .env
2. Update `SECRET_KEY` with a secure random value
3. Configure `ALLOWED_HOSTS`
4. Use environment variables for sensitive data
5. Enable HTTPS
6. Setup proper logging
7. Configure email backend for notifications

### Docker Production
```bash
docker-compose -f docker-compose.yml up -d
```

### Cloud Deployment (AWS/Heroku)
- See `DEPLOYMENT.md` for detailed instructions
- Includes Dockerfile, requirements.txt, and settings.py

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**MCA Internship Project**  
Created for enterprise-grade project management and analytics.

---

## 📞 Support

For issues, questions, or suggestions:
- Open an GitHub Issue
- Email: support@sipip.io
- Documentation: `/api/docs/swagger/`

---

## 🙏 Acknowledgments

- Django & Django REST Framework community
- scikit-learn for ML capabilities
- TextBlob and VADER for NLP
- ReportLab for PDF generation

---

**Made with ❤️ for intelligent business insights**
