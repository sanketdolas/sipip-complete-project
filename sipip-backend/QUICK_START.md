# 🚀 SIPIP Portal — Quick Start Guide

## ⚡ 5-Minute Setup (Using Docker)

**Fastest way to get running:**

```bash
# 1. Clone/Download and enter directory
cd sipip-backend

# 2. Create .env file
cp .env.example .env

# 3. Start everything with Docker
docker-compose up -d

# 4. Run migrations
docker-compose exec web python manage.py migrate

# 5. Create superuser
docker-compose exec web python manage.py createsuperuser

# 6. Seed data
docker-compose exec web python manage.py seed_data
```

**Done! Access:**
- API: http://localhost:8000/api/
- Swagger Docs: http://localhost:8000/api/docs/swagger/
- Admin Panel: http://localhost:8000/admin/

---

## 📋 30-Minute Manual Setup (Without Docker)

### Step 1: Prerequisites
```bash
# Install Python 3.10+
python --version

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
python -m textblob.download_corpora
python -c "import nltk; nltk.download('vader_lexicon')"
```

### Step 3: Setup Database
```bash
# Create MySQL database
mysql -u root -p
CREATE DATABASE sipip_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'sipip'@'localhost' IDENTIFIED BY 'sipip_pass';
GRANT ALL PRIVILEGES ON sipip_db.* TO 'sipip'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### Step 4: Configure Environment
```bash
cp .env.example .env
# Edit .env:
# DB_NAME=sipip_db
# DB_USER=sipip
# DB_PASSWORD=sipip_pass
# DB_HOST=localhost
```

### Step 5: Initialize Database
```bash
python manage.py migrate
python manage.py createsuperuser
```

### Step 6: Load Sample Data
```bash
python manage.py seed_data
```

### Step 7: Run Development Server
```bash
python manage.py runserver
```

**Access:**
- API: http://127.0.0.1:8000/api/
- Admin: http://127.0.0.1:8000/admin/
- Swagger: http://127.0.0.1:8000/api/docs/swagger/

---

## 🔑 Default Credentials

| User | Email | Password |
|------|-------|----------|
| Admin | admin@sipip.io | Admin@2024 |
| Employee | john@sipip.io | Emp@2024 |
| Stakeholder | client@sipip.io | Stake@2024 |

---

## 📱 Test an API Endpoint

**Login and Get Token:**
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@sipip.io",
    "password": "Admin@2024"
  }'
```

**Response will include `access` token:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Use Token to Access Protected Endpoint:**
```bash
curl -X GET http://localhost:8000/api/auth/me/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

## 🛑 Stop Services

**Docker:**
```bash
docker-compose down
```

**Development Server:**
```
Press Ctrl+C
```

---

## 🐛 Troubleshooting

### Issue: Database Connection Error
```
Solution: Check MySQL is running and credentials in .env match
docker-compose up db  # Use Docker MySQL
```

### Issue: Module Not Found
```
Solution: Reinstall dependencies
pip install -r requirements.txt
```

### Issue: Port 8000 Already in Use
```
Solution: Use different port
python manage.py runserver 8001
```

### Issue: Permission Denied on manage.py (Unix)
```
Solution: Make executable
chmod +x manage.py
```

---

## 📊 Useful Commands

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create new app
python manage.py startapp app_name

# Run tests
python manage.py test

# Clear all data and reseed
python manage.py flush --no-input
python manage.py migrate
python manage.py seed_data

# View database shell
python manage.py dbshell

# Collect static files
python manage.py collectstatic --noinput

# Create superuser
python manage.py createsuperuser

# Check for issues
python manage.py check
```

---

## 📚 API Endpoints Overview

**Authentication**
- `POST /api/auth/login/` — Login
- `POST /api/auth/register/` — Register
- `GET /api/auth/me/` — Current user profile

**Projects**
- `GET /api/projects/projects/` — List projects
- `POST /api/projects/projects/` — Create project

**Tasks**
- `GET /api/projects/tasks/` — List tasks
- `POST /api/projects/tasks/` — Create task

**Analytics**
- `GET /api/analytics/dashboard/admin/` — Admin dashboard
- `GET /api/analytics/ai/predictions/` — Performance predictions
- `POST /api/analytics/ai/sentiment/` — Sentiment analysis

**Reports**
- `GET /api/reports/kpi/pdf/` — Export KPI PDF
- `GET /api/reports/kpi/excel/` — Export KPI Excel

Full API docs: http://localhost:8000/api/docs/swagger/

---

## 🎯 Next Steps

1. **Explore the Admin Panel**
   - Visit http://localhost:8000/admin/
   - Login with admin credentials
   - View created users, projects, tasks

2. **Test API Endpoints**
   - Use Swagger UI at http://localhost:8000/api/docs/swagger/
   - Try login, register, dashboard endpoints

3. **Connect Frontend**
   - Copy the HTML frontend from `/stakeholder-portal/`
   - Update API_BASE_URL to http://localhost:8000/api/
   - Open in browser and login

4. **Generate Reports**
   - Visit http://localhost:8000/api/reports/kpi/pdf/
   - Export performance reports as PDF/Excel

5. **Check AI Predictions**
   - Visit http://localhost:8000/api/analytics/ai/predictions/
   - View ML-powered performance predictions

---

## 📞 Need Help?

1. Check logs: `docker-compose logs web` (Docker) or terminal output
2. Review README.md for detailed documentation
3. Check IMPLEMENTATION_GUIDE.md for file structure
4. Visit Swagger UI for API documentation

---

## ✨ You're All Set!

The SIPIP Portal is now running with:
- ✅ Full Django backend
- ✅ MySQL database with sample data
- ✅ REST API with 20+ endpoints
- ✅ JWT authentication
- ✅ Role-based access control
- ✅ AI/ML capabilities
- ✅ Admin interface
- ✅ API documentation

**Happy coding! 🚀**
