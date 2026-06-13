# 📱 **SIPIP MOBILE APP - SETUP & RUN GUIDE**

## **WHAT YOU'LL CREATE**

A mobile app (iOS & Android) with:
- ✅ Login screen
- ✅ Dashboard
- ✅ Projects list
- ✅ Tasks management
- ✅ Employees list
- ✅ Real-time sync

---

## **STEP 1: INSTALL EXPO CLI**

Open PowerShell and run:

```powershell
npm install -g expo-cli
```

Wait for installation to complete.

---

## **STEP 2: NAVIGATE TO MOBILE PROJECT**

```powershell
cd C:\Users\DELL\Desktop\sipip-complete-project\sipip-mobile
```

---

## **STEP 3: INSTALL DEPENDENCIES**

```powershell
npm install
```

Wait 2-3 minutes for all dependencies to install.

---

## **STEP 4: UPDATE API URL**

The mobile app needs to connect to your backend.

**Edit file:** `src/api/client.js`

Find this line:
```javascript
const API_URL = 'http://192.168.x.x:8000/api';
```

Replace `192.168.x.x` with your computer's IP address:

### **How to find your IP:**

1. Open PowerShell
2. Run: `ipconfig`
3. Look for "IPv4 Address" (usually starts with 192.168.x.x)
4. Copy that IP address

**Example:**
```javascript
const API_URL = 'http://192.168.1.100:8000/api';
```

---

## **STEP 5: INSTALL ASYNC STORAGE**

```powershell
npx expo install @react-native-async-storage/async-storage
```

---

## **STEP 6: INSTALL EXPO VECTOR ICONS**

```powershell
npx expo install @expo/vector-icons
```

---

## **STEP 7: START THE APP**

```powershell
npm start
```

Wait for the Expo CLI to start. You'll see:

```
Expo DevTools is running at http://localhost:19002
```

---

## **STEP 8: RUN ON YOUR DEVICE**

### **Option A: Run on Phone (Recommended)**

1. **Download Expo Go app** on your phone:
   - iPhone: App Store
   - Android: Google Play

2. **In PowerShell, press:**
   - `i` for iOS simulator (Mac only)
   - `a` for Android emulator
   - `w` for web browser

3. **Scan the QR code** with your phone using Expo Go app

4. **App loads on your phone!** 🎉

### **Option B: Run on Emulator**

1. **Android:**
   - Need Android Studio installed
   - Press `a` in PowerShell

2. **iOS:**
   - Mac only
   - Need Xcode installed
   - Press `i` in PowerShell

---

## **STEP 9: LOGIN TO APP**

Use credentials:
- **Email**: admin@sipip.io
- **Password**: admin123456

---

## **STEP 10: TEST FEATURES**

✅ Navigate between tabs (Dashboard, Projects, Tasks, Employees)
✅ Pull to refresh
✅ Change task status
✅ See real-time updates

---

## **TROUBLESHOOTING**

### **"Cannot find backend"**

Make sure:
1. Backend is running: `docker ps`
2. Updated API URL with correct IP
3. Phone/emulator is on same network as computer

### **"Module not found" error**

Run again:
```powershell
npm install
```

### **"Port 19000 already in use"**

Kill previous process:
```powershell
lsof -i :19000
kill -9 <PID>
```

---

## **BUILD FOR PRODUCTION**

### **Android APK:**
```powershell
eas build --platform android
```

### **iOS App:**
```powershell
eas build --platform ios
```

(Requires EAS account)

---

## **NEXT STEPS**

1. Test on your phone
2. Add more features
3. Build APK/IPA for distribution
4. Submit to App Store/Play Store

---

## **IMPORTANT NOTES**

- 📱 App works on both iOS & Android
- 🔄 Auto-refreshes every 5 seconds
- 🔐 Stores JWT token securely
- 🌐 Syncs with backend in real-time
- 💾 Data persists offline (read-only mode)

---

**Ready to build?** Follow the steps above! 🚀
