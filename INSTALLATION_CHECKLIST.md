# Installation & Testing Checklist

## ✅ Pre-Installation Requirements

- [ ] Python 3.8+ installed (`python --version`)
- [ ] Node.js 14+ installed (`node --version`)
- [ ] npm installed (`npm --version`)
- [ ] Git installed (`git --version`)
- [ ] 2GB free disk space

## 📦 Backend Installation

### Step 1: Setup Virtual Environment
- [ ] Navigate to `backend` directory
- [ ] Create virtual environment: `python -m venv venv`
- [ ] Activate venv:
  - Windows: `venv\Scripts\activate`
  - Mac/Linux: `source venv/bin/activate`
- [ ] Verify activation (prompt shows `(venv)`)

### Step 2: Install Dependencies
- [ ] Run `pip install -r requirements.txt`
- [ ] Wait for all packages to install
- [ ] Check for errors in installation
- [ ] Verify Django installed: `python -m django --version`

### Step 3: Database Setup
- [ ] Run `python manage.py makemigrations`
- [ ] Run `python manage.py migrate`
- [ ] Verify `db.sqlite3` file created
- [ ] (Optional) Create superuser: `python manage.py createsuperuser`

### Step 4: Start Backend Server
- [ ] Run `python manage.py runserver`
- [ ] Check terminal shows: "Starting development server at http://127.0.0.1:8000/"
- [ ] Open browser to `http://localhost:8000/admin`
- [ ] Verify Django admin page loads

## 🌐 Web Frontend Installation

### Step 1: Install Dependencies
- [ ] Navigate to `frontend-web` directory
- [ ] Run `npm install`
- [ ] Wait for all packages to install (may take 2-5 minutes)
- [ ] Check for warnings (ignore peer dependency warnings)

### Step 2: Start Development Server
- [ ] Run `npm start`
- [ ] Browser should auto-open to `http://localhost:3000`
- [ ] Verify React app loads with login page
- [ ] Check browser console for errors (F12)

## 🖥️ Desktop Application Installation

### Step 1: Setup Virtual Environment
- [ ] Navigate to `frontend-desktop` directory
- [ ] Create virtual environment: `python -m venv venv`
- [ ] Activate venv
- [ ] Verify activation

### Step 2: Install Dependencies
- [ ] Run `pip install -r requirements.txt`
- [ ] Wait for PyQt5 and matplotlib to install
- [ ] Check for errors

### Step 3: Start Desktop App
- [ ] Run `python main.py`
- [ ] Verify login window opens
- [ ] Check for any import errors

## 🧪 Functionality Testing

### Authentication Tests
- [ ] **Register new user**
  - Click "Register" tab
  - Enter username, email, password
  - Submit form
  - Verify success message
  - Verify auto-login

- [ ] **Login existing user**
  - Enter credentials
  - Click "Login"
  - Verify dashboard loads
  - Verify username shows in navbar

- [ ] **Logout**
  - Click "Logout" button
  - Verify returns to login page
  - Verify can't access protected routes

### Data Upload Tests
- [ ] **Upload CSV (Web)**
  - Navigate to "Upload Data"
  - Enter dataset name
  - Select `sample_equipment_data.csv`
  - Click "Upload Dataset"
  - Verify success message
  - Verify redirects to dataset detail

- [ ] **Upload CSV (Desktop)**
  - Click "Upload Data"
  - Drag and drop CSV file
  - Or use "Browse Files"
  - Enter dataset name
  - Click "Upload Dataset"
  - Verify success message

- [ ] **Invalid file upload**
  - Try uploading .txt file
  - Verify error message shows
  - Try uploading CSV with wrong columns
  - Verify error message shows

### Dashboard Tests
- [ ] **Statistics display**
  - Verify "Total Datasets" card shows correct count
  - Verify "Total Equipment" card shows correct count
  - Verify "Avg Flowrate" shows number
  - Verify "Avg Pressure" shows number

- [ ] **Charts render**
  - Verify pie chart displays
  - Verify bar chart displays
  - Charts have labels and data
  - No console errors

- [ ] **Recent datasets**
  - Verify list shows uploaded datasets
  - Click dataset card
  - Verify navigates to detail page

### Dataset Detail Tests
- [ ] **Overview tab**
  - Summary cards show correct data
  - Charts display properly
  - No visual glitches

- [ ] **Data Table tab**
  - All equipment rows display
  - All 5 columns visible
  - Data is readable
  - Can scroll if many rows

- [ ] **Charts tab**
  - Pie chart displays
  - Bar chart displays
  - Charts are centered and sized well

- [ ] **PDF Download**
  - Click "Download PDF" button
  - File downloads successfully
  - Open PDF and verify content
  - Check formatting is professional

### History Tests
- [ ] **View all datasets**
  - Navigate to "History"
  - All datasets listed (max 5)
  - Info displays correctly

- [ ] **Delete dataset**
  - Click "Delete" button
  - Confirm deletion
  - Verify dataset removed
  - Verify list updates

- [ ] **View details**
  - Click "View Details"
  - Verify navigates to detail page

### Cross-Platform Tests
- [ ] **Data synchronization**
  - Upload dataset on web
  - Refresh desktop app
  - Verify dataset appears
  - Upload on desktop
  - Check web app
  - Verify synchronization works

### Error Handling Tests
- [ ] **Backend offline**
  - Stop backend server
  - Try any action in frontend
  - Verify error message shows

- [ ] **Invalid credentials**
  - Try login with wrong password
  - Verify error message

- [ ] **Network errors**
  - Simulate slow connection
  - Verify loading states

## 🎨 UI/UX Tests

### Visual Tests
- [ ] All fonts render correctly
- [ ] Colors are consistent
- [ ] Buttons have hover effects
- [ ] Forms have proper validation
- [ ] Icons display correctly
- [ ] Layout is responsive (web)
- [ ] No overlapping elements
- [ ] Proper spacing and padding

### Interaction Tests
- [ ] Buttons click smoothly
- [ ] Forms submit properly
- [ ] Navigation works correctly
- [ ] Modals open and close
- [ ] Drag-and-drop works
- [ ] File selection works
- [ ] Charts are interactive (hover effects)

## 🔍 Code Quality Checks

### Backend
- [ ] No syntax errors
- [ ] All imports work
- [ ] Models properly defined
- [ ] API endpoints return correct data
- [ ] Serializers validate data
- [ ] Views handle errors

### Web Frontend
- [ ] No console errors
- [ ] All imports resolve
- [ ] Components render without warnings
- [ ] API calls work
- [ ] Routing functions properly
- [ ] State management works

### Desktop Frontend
- [ ] No import errors
- [ ] All widgets display
- [ ] API client works
- [ ] Charts render
- [ ] Signals and slots connected

## 📊 Performance Tests

- [ ] Backend responds quickly (<1s for most requests)
- [ ] Web app loads fast
- [ ] Desktop app opens quickly
- [ ] Charts render smoothly
- [ ] File upload handles 1MB+ files
- [ ] No memory leaks during extended use

## 🐛 Common Issues & Solutions

### Issue: Port 8000 already in use
**Solution:** 
```bash
python manage.py runserver 8001
# Update API URL in frontends
```

### Issue: npm install fails
**Solution:**
```bash
rm -rf node_modules package-lock.json
npm cache clean --force
npm install
```

### Issue: PyQt5 import error
**Solution:**
```bash
pip uninstall PyQt5
pip install PyQt5 --force-reinstall
```

### Issue: CORS errors in browser
**Solution:** Verify `CORS_ALLOW_ALL_ORIGINS = True` in Django settings

### Issue: Database locked
**Solution:** Close all connections and restart backend

## ✅ Final Checklist

- [ ] All three components run simultaneously
- [ ] Can complete full workflow (register → upload → view → download)
- [ ] No critical errors in any console
- [ ] UI looks professional
- [ ] Data persists after refresh
- [ ] PDF generation works
- [ ] Authentication works
- [ ] Both frontends can access same data

## 🎯 Success Criteria

If you can check ALL of these, installation is successful:

✅ Backend server running on port 8000
✅ Web app running on port 3000  
✅ Desktop app window opens
✅ Can register and login
✅ Can upload sample CSV
✅ Dashboard shows data with charts
✅ Can view dataset details
✅ Can download PDF report
✅ Can delete datasets
✅ Data syncs between web and desktop

---

**Congratulations!** If all checks pass, your Chemical Equipment Visualizer is fully operational! 🎉
