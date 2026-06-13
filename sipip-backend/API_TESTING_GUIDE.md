# 🚀 SIPIP PORTAL API TESTING GUIDE
# Test all endpoints step by step

## BASE URL
Base URL: http://localhost:8000/api

## ========================
## 1️⃣ AUTHENTICATION TESTS
## ========================

### 1.1 Login (Get JWT Token)
METHOD: POST
ENDPOINT: /api/auth/login/
BODY: {
  "email": "admin@sipip.io",
  "password": "admin123456"
}
RESPONSE: {access_token, refresh_token, user_info}
✅ STATUS: 200 OK

---

### 1.2 Get Current User
METHOD: GET
ENDPOINT: /api/auth/me/
HEADERS: Authorization: Bearer {access_token}
✅ STATUS: 200 OK

---

### 1.3 Register New User
METHOD: POST
ENDPOINT: /api/auth/register/
BODY: {
  "email": "newuser@sipip.io",
  "first_name": "New",
  "last_name": "User",
  "password": "newpass123456"
}
✅ STATUS: 201 CREATED

---

### 1.4 Change Password
METHOD: POST
ENDPOINT: /api/auth/change-password/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "old_password": "admin123456",
  "new_password": "newpassword123"
}
✅ STATUS: 200 OK

---

## ========================
## 2️⃣ USER MANAGEMENT TESTS
## ========================

### 2.1 List All Users
METHOD: GET
ENDPOINT: /api/auth/users/
HEADERS: Authorization: Bearer {access_token}
QUERY PARAMS: ?page=1&page_size=10&ordering=-date_joined
✅ STATUS: 200 OK
RESPONSE: {
  "count": 7,
  "next": null,
  "previous": null,
  "results": [{user_objects}]
}

---

### 2.2 Get Specific User
METHOD: GET
ENDPOINT: /api/auth/users/{user_id}/
HEADERS: Authorization: Bearer {access_token}
✅ STATUS: 200 OK

---

### 2.3 Update User Profile
METHOD: PATCH
ENDPOINT: /api/auth/users/{user_id}/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "first_name": "Updated",
  "last_name": "Name",
  "bio": "Updated bio"
}
✅ STATUS: 200 OK

---

## ========================
## 3️⃣ EMPLOYEES TESTS
## ========================

### 3.1 List All Employees
METHOD: GET
ENDPOINT: /api/auth/employees/
HEADERS: Authorization: Bearer {access_token}
QUERY PARAMS: ?page=1&page_size=10&department=Engineering
✅ STATUS: 200 OK
RESPONSE: {
  "count": 4,
  "results": [{
    "id": "...",
    "user": {...},
    "employee_id": "EMP001",
    "department": "Engineering",
    "designation": "Senior Developer",
    "join_date": "2026-05-28",
    "current_kpi_score": 0
  }]
}

---

### 3.2 Get Specific Employee
METHOD: GET
ENDPOINT: /api/auth/employees/{employee_id}/
HEADERS: Authorization: Bearer {access_token}
✅ STATUS: 200 OK

---

### 3.3 Update Employee Info
METHOD: PATCH
ENDPOINT: /api/auth/employees/{employee_id}/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "current_kpi_score": 85.5,
  "designation": "Lead Developer"
}
✅ STATUS: 200 OK

---

## ========================
## 4️⃣ STAKEHOLDERS TESTS
## ========================

### 4.1 List All Stakeholders
METHOD: GET
ENDPOINT: /api/auth/stakeholders/
HEADERS: Authorization: Bearer {access_token}
QUERY PARAMS: ?page=1&page_size=10
✅ STATUS: 200 OK
RESPONSE: {
  "count": 2,
  "results": [{
    "id": "...",
    "user": {...},
    "company_name": "TechCorp Inc.",
    "industry": "Technology",
    "contact_email": "contact@techcorp.io",
    "contract_value": "50000.00"
  }]
}

---

### 4.2 Get Specific Stakeholder
METHOD: GET
ENDPOINT: /api/auth/stakeholders/{stakeholder_id}/
HEADERS: Authorization: Bearer {access_token}
✅ STATUS: 200 OK

---

### 4.3 Update Stakeholder
METHOD: PATCH
ENDPOINT: /api/auth/stakeholders/{stakeholder_id}/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "contract_value": "75000.00",
  "industry": "SaaS"
}
✅ STATUS: 200 OK

---

## ========================
## 5️⃣ PROJECTS TESTS
## ========================

### 5.1 List All Projects
METHOD: GET
ENDPOINT: /api/projects/projects/
HEADERS: Authorization: Bearer {access_token}
QUERY PARAMS: ?page=1&page_size=10&status=active&ordering=-created_at
✅ STATUS: 200 OK
RESPONSE: {
  "count": 3,
  "results": [{
    "id": "uuid",
    "name": "AI Analytics Platform",
    "description": "...",
    "status": "active",
    "priority": "high",
    "budget": "50000.00",
    "spent": "0.00",
    "progress": 0,
    "start_date": "2026-05-28",
    "deadline": "2026-08-26",
    "manager": {...},
    "client": {...}
  }]
}

---

### 5.2 Get Specific Project
METHOD: GET
ENDPOINT: /api/projects/projects/{project_id}/
HEADERS: Authorization: Bearer {access_token}
✅ STATUS: 200 OK

---

### 5.3 Create New Project
METHOD: POST
ENDPOINT: /api/projects/projects/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "name": "New Project",
  "description": "Project description",
  "status": "planning",
  "priority": "high",
  "budget": "50000.00",
  "start_date": "2026-06-01",
  "deadline": "2026-09-01"
}
✅ STATUS: 201 CREATED

---

### 5.4 Update Project
METHOD: PATCH
ENDPOINT: /api/projects/projects/{project_id}/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "status": "active",
  "progress": 25,
  "spent": "10000.00"
}
✅ STATUS: 200 OK

---

### 5.5 Delete Project
METHOD: DELETE
ENDPOINT: /api/projects/projects/{project_id}/
HEADERS: Authorization: Bearer {access_token}
✅ STATUS: 204 NO CONTENT

---

## ========================
## 6️⃣ TASKS TESTS
## ========================

### 6.1 List All Tasks
METHOD: GET
ENDPOINT: /api/projects/tasks/
HEADERS: Authorization: Bearer {access_token}
QUERY PARAMS: ?page=1&status=active&ordering=due_date
✅ STATUS: 200 OK
RESPONSE: {
  "count": 6,
  "results": [{
    "id": "uuid",
    "task_code": "T0001",
    "title": "Task Title",
    "description": "...",
    "project": {...},
    "assignee": {...},
    "status": "active",
    "priority": "high",
    "progress": 50,
    "due_date": "2026-06-11",
    "delay_days": 0
  }]
}

---

### 6.2 Get Specific Task
METHOD: GET
ENDPOINT: /api/projects/tasks/{task_id}/
HEADERS: Authorization: Bearer {access_token}
✅ STATUS: 200 OK

---

### 6.3 Create New Task
METHOD: POST
ENDPOINT: /api/projects/tasks/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "project": "project_uuid",
  "title": "New Task",
  "description": "Task description",
  "assignee": "employee_uuid",
  "status": "pending",
  "priority": "high",
  "due_date": "2026-06-15"
}
✅ STATUS: 201 CREATED

---

### 6.4 Update Task
METHOD: PATCH
ENDPOINT: /api/projects/tasks/{task_id}/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "status": "completed",
  "progress": 100
}
✅ STATUS: 200 OK

---

## ========================
## 7️⃣ MILESTONES TESTS
## ========================

### 7.1 List All Milestones
METHOD: GET
ENDPOINT: /api/projects/milestones/
HEADERS: Authorization: Bearer {access_token}
✅ STATUS: 200 OK
RESPONSE: {
  "count": 3,
  "results": [{
    "id": "uuid",
    "project": {...},
    "title": "Phase 1",
    "description": "...",
    "status": "in_progress",
    "due_date": "2026-06-27"
  }]
}

---

### 7.2 Create Milestone
METHOD: POST
ENDPOINT: /api/projects/milestones/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "project": "project_uuid",
  "title": "Phase 2",
  "description": "Second phase",
  "status": "upcoming",
  "due_date": "2026-07-27"
}
✅ STATUS: 201 CREATED

---

## ========================
## 8️⃣ KPI METRICS TESTS
## ========================

### 8.1 List KPI Metrics
METHOD: GET
ENDPOINT: /api/projects/kpi-metrics/
HEADERS: Authorization: Bearer {access_token}
QUERY PARAMS: ?employee={employee_id}&period=2024-Q4
✅ STATUS: 200 OK

---

### 8.2 Create KPI Metric
METHOD: POST
ENDPOINT: /api/projects/kpi-metrics/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "employee": "employee_uuid",
  "period": "2026-Q2",
  "category": "Performance",
  "metric_name": "Tasks Completed",
  "target_value": 20,
  "actual_value": 18,
  "weight": 1.0
}
✅ STATUS: 201 CREATED

---

## ========================
## 9️⃣ ATTENDANCE TESTS
## ========================

### 9.1 List Attendance Records
METHOD: GET
ENDPOINT: /api/projects/attendance/
HEADERS: Authorization: Bearer {access_token}
QUERY PARAMS: ?employee={employee_id}&date=2026-05-28
✅ STATUS: 200 OK

---

### 9.2 Mark Attendance
METHOD: POST
ENDPOINT: /api/projects/attendance/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "employee": "employee_uuid",
  "date": "2026-05-28",
  "status": "present",
  "check_in": "09:00:00",
  "check_out": "18:00:00"
}
✅ STATUS: 201 CREATED

---

## ========================
## 🔟 FEEDBACK TESTS
## ========================

### 10.1 List Feedback
METHOD: GET
ENDPOINT: /api/projects/feedback/
HEADERS: Authorization: Bearer {access_token}
✅ STATUS: 200 OK

---

### 10.2 Submit Feedback
METHOD: POST
ENDPOINT: /api/projects/feedback/
HEADERS: Authorization: Bearer {access_token}
BODY: {
  "feedback_type": "employee",
  "subject": "Great Project",
  "message": "The project was well executed",
  "rating": 5,
  "project": "project_uuid"
}
✅ STATUS: 201 CREATED

---

## ========================
## 🔐 FILTERING & SORTING
## ========================

### Common Query Parameters:
- ?page=1 - Pagination
- ?page_size=10 - Items per page
- ?ordering=field_name - Sort ascending
- ?ordering=-field_name - Sort descending (add -)
- ?search=keyword - Search by name/email
- ?status=active - Filter by status
- ?department=Engineering - Filter by department

### Examples:
GET /api/auth/employees/?department=Engineering&ordering=designation
GET /api/projects/projects/?status=active&page=1
GET /api/projects/tasks/?assignee={employee_id}&ordering=-due_date

---

## ========================
## 🎯 QUICK TESTING WORKFLOW
## ========================

1. ✅ Login: POST /api/auth/login/ (get token)
2. ✅ View Users: GET /api/auth/users/
3. ✅ View Employees: GET /api/auth/employees/
4. ✅ View Projects: GET /api/projects/projects/
5. ✅ View Tasks: GET /api/projects/tasks/
6. ✅ Update Task: PATCH /api/projects/tasks/{id}/ (mark as done)
7. ✅ Create Feedback: POST /api/projects/feedback/
8. ✅ View Analytics: GET /api/analytics/

---

## ========================
## ⚙️ AUTHENTICATION HEADER
## ========================

For ALL authenticated requests, include:

Headers: {
  "Authorization": "Bearer {your_access_token}",
  "Content-Type": "application/json"
}

Example in curl:
curl -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIs..." \
     -H "Content-Type: application/json" \
     http://localhost:8000/api/auth/users/

---

## ========================
## 📍 ERROR CODES
## ========================

200 OK - Success
201 Created - Resource created
204 No Content - Success (no response body)
400 Bad Request - Invalid data
401 Unauthorized - Missing/invalid token
403 Forbidden - Permission denied
404 Not Found - Resource not found
405 Method Not Allowed - Wrong HTTP method
500 Server Error - Backend error

---

## ========================
## 🚀 START TESTING
## ========================

1. Open: http://localhost:8000/api/
2. Try "Test API" button on each endpoint
3. For complex tests, use Postman or curl
4. Reference this guide for all endpoints
