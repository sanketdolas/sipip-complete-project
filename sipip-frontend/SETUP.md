# 🚀 SIPIP FRONTEND - SETUP GUIDE

## **BEFORE YOU START**

Make sure you have:
- ✅ Node.js installed (Download from https://nodejs.org/)
- ✅ npm or yarn
- ✅ Backend running on http://localhost:8000

---

## **STEP 1: VERIFY NODE.JS & NPM**

Open PowerShell or Command Prompt and run:

```bash
node --version
npm --version
```

You should see version numbers like:
```
v18.16.0
9.6.7
```

---

## **STEP 2: NAVIGATE TO PROJECT**

```bash
cd C:\Users\DELL\Desktop\sipip-complete-project\sipip-frontend
```

---

## **STEP 3: INSTALL DEPENDENCIES**

```bash
npm install
```

This will:
- Download React and dependencies
- Install axios for API calls
- Install react-router for navigation
- Take 2-5 minutes depending on internet speed

**Expected output:**
```
added 1234 packages, and audited 1235 packages in 2m
```

---

## **STEP 4: START THE DEVELOPMENT SERVER**

```bash
npm start
```

This will:
- Start React development server
- Open browser automatically (or navigate to http://localhost:3000)
- Show file changes in real-time

**Expected output:**
```
Compiled successfully!

You can now view sipip-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

---

## **STEP 5: LOGIN TO THE APP**

The app will open at http://localhost:3000 with login page.

Default credentials:
- **Email**: admin@sipip.io
- **Password**: admin123456

---

## **STEP 6: EXPLORE THE APP**

After login, you'll see:
- **Left Side**: Projects list with all 4 projects (including the new one you created!)
- **Right Side**: Tasks list with all 6 tasks
- **Features**:
  - Filter projects by status
  - Delete projects
  - Change task status (click dropdown)
  - View project details
  - Real-time updates

---

## **TROUBLESHOOTING**

### Port already in use (3000)
```bash
# Use a different port
set PORT=3001 && npm start
```

### Backend not responding
- Make sure backend is running: `docker compose ps`
- Backend should be on http://localhost:8000/api

### Module not found errors
```bash
# Clear node_modules and reinstall
rm -r node_modules
npm install
```

### Clear browser cache
- Press `Ctrl + Shift + Delete` (Windows) or `Cmd + Shift + Delete` (Mac)
- Clear cookies and cache
- Refresh page

---

## **FILE STRUCTURE**

```
sipip-frontend/
├── public/
│   └── index.html
├── src/
│   ├── api/
│   │   └── client.js           (API calls)
│   ├── components/
│   │   ├── Auth.jsx            (Login page)
│   │   ├── ProjectsList.jsx    (Projects component)
│   │   └── TasksList.jsx       (Tasks component)
│   ├── App.jsx                 (Main app)
│   ├── index.js                (Entry point)
│   └── index.css               (Styles)
├── package.json
└── .gitignore
```

---

## **NEXT STEPS**

After running the app:

1. **Test the features:**
   - Login
   - View projects
   - Filter projects
   - Change task status
   - Delete a project
   - Refresh page (data persists!)

2. **Explore the code:**
   - Check `src/api/client.js` - API integration
   - Check `src/components/ProjectsList.jsx` - Component structure
   - Check `src/index.css` - Styling

3. **Try modifying:**
   - Change colors in `index.css`
   - Add new fields in components
   - Create new endpoints

---

## **USEFUL COMMANDS**

```bash
# Start development server
npm start

# Build for production
npm run build

# Run tests
npm test

# Stop the server
Ctrl + C
```

---

## **COMMON QUESTIONS**

**Q: Can I change the backend URL?**
A: Yes, edit `src/api/client.js` line: `baseURL: 'http://localhost:8000/api'`

**Q: How do I add more features?**
A: Create new components in `src/components/` folder following same pattern

**Q: How do I deploy this?**
A: Run `npm run build` then deploy the `build/` folder to hosting

---

## **READY?**

Run: `npm install && npm start`

Then open http://localhost:3000 and enjoy! 🎉
