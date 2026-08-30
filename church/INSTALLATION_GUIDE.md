# Church Django Backend - Complete Installation Guide

## Complete Step-by-Step Installation

### Prerequisites
- Python 3.8 or higher
- Windows, macOS, or Linux
- Terminal/Command prompt access
- Code editor (VS Code recommended)

---

## 🚀 STEP 1: Initial Setup (15 minutes)

### 1.1 Open Terminal
- **Windows**: Press `Win + R`, type `cmd`, press Enter
- **macOS**: Press `Cmd + Space`, type `Terminal`, press Enter
- **Linux**: Press `Ctrl + Alt + T`

### 1.2 Navigate to Project
```bash
cd "c:\Users\Mwaluma\Downloads\true_church\church_project"
```

### 1.3 Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

After activation, you should see `(venv)` at the start of your terminal line.

### 1.4 Upgrade pip
```bash
python -m pip install --upgrade pip
```

---

## 📦 STEP 2: Install Dependencies (5 minutes)

```bash
pip install -r requirements.txt
```

Wait for installation to complete. You should see "Successfully installed" message.

---

## 🗄️ STEP 3: Setup Database (10 minutes)

### 3.1 Run Migrations
```bash
python manage.py migrate
```

This creates the database and tables. You should see output like:
```
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  ...
```

### 3.2 Create Admin User
```bash
python manage.py createsuperuser
```

Follow the prompts:
- Username: `admin`
- Email: `admin@church.org`
- Password: `securepassword123`
- Confirm password: `securepassword123`

---

## 🌱 STEP 4: Load Sample Data (5 minutes)

### 4.1 Seed Database
```bash
python manage.py seed_data
```

You should see:
```
✓ Parish information created
✓ Clergy members created
✓ Sermons created
✓ Announcements created
✓ Events created
✓ Family members created
✓ Families created
✓ Donation types created
✓ Payment methods created

✅ All sample data created successfully!
```

---

## 🚀 STEP 5: Run Development Server (5 minutes)

### 5.1 Start Server
```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

### 5.2 Access the Application
Open your web browser and go to:

| URL | Purpose |
|-----|---------|
| http://localhost:8000 | Main website |
| http://localhost:8000/admin | Admin panel (use admin/securepassword123) |
| http://localhost:8000/api | REST API |
| http://localhost:8000/api/payments | Payments API |

---

## ✅ STEP 6: Verify Installation

### 6.1 Check Website Pages
- [ ] **Home** → http://localhost:8000/
- [ ] **Clergy** → http://localhost:8000/clergy/
- [ ] **Sermons** → http://localhost:8000/sermons/
- [ ] **Events** → http://localhost:8000/events/
- [ ] **Donate** → http://localhost:8000/donate/
- [ ] **Contact** → http://localhost:8000/contact/

### 6.2 Check Admin Panel
- [ ] Go to http://localhost:8000/admin
- [ ] Login with username and password you created
- [ ] Should see all the models listed

### 6.3 Check API
- [ ] Go to http://localhost:8000/api
- [ ] Should see:
  - Clergy
  - Sermons
  - Events
  - Announcements
  - Etc.

---

## 💳 STEP 7: Configure M-Pesa (20 minutes)

### 7.1 Get M-Pesa Credentials
1. Go to https://developer.safaricom.co.ke/
2. Click "Login" or "Sign Up"
3. Create an account/log in
4. Go to "Apps" → "New Application"
5. Fill in the form:
   - **App name**: "Church Donations"
   - **App description**: "Payment system for church donations"
6. Accept terms and create
7. You'll get:
   - Consumer Key
   - Consumer Secret

### 7.2 Update Django Settings
1. Open `church_project/church/settings.py`
2. Find the `PAYMENT_CONFIG` section (around line 140)
3. Replace with your credentials:

```python
PAYMENT_CONFIG = {
    'MPESA_SANDBOX_URL': 'https://sandbox.safaricom.co.ke',
    'MPESA_LIVE_URL': 'https://api.safaricom.co.ke',
    'MPESA_CONSUMER_KEY': 'YOUR_CONSUMER_KEY_HERE',
    'MPESA_CONSUMER_SECRET': 'YOUR_CONSUMER_SECRET_HERE',
    'MPESA_BUSINESS_SHORTCODE': '174379',
    'MPESA_PASSKEY': 'bfb279f9ba9b9d405b00981c0815e9d5d3d5fdf31',
    'CALLBACK_URL': 'http://localhost:8000/api/payments/mpesa-callback/',
}
```

### 7.3 Configure Till Numbers in Admin
1. Go to http://localhost:8000/admin
2. Click "Payments" → "Payment methods"
3. View the existing till numbers (already created)
4. You can edit or add more as needed

---

## 🎯 STEP 8: Test Payment System

### 8.1 Create Test Donation
1. Go to http://localhost:8000/donate/
2. Fill the form:
   - **Donation Type**: "Tithe"
   - **Amount**: "100"
   - **Payment Method**: "Tithes & Offerings"
   - **Your Name**: "Test User"
3. Click "Proceed to M-Pesa"
4. In development, it will show mock response

### 8.2 Check Donation in Admin
1. Go to http://localhost:8000/admin
2. Click "Payments" → "Donations"
3. You should see your test donation with status "Pending"

---

## 📝 STEP 9: Add Your Own Content

### 9.1 Add Clergy
1. Go to http://localhost:8000/admin
2. Click "Core" → "Clergy" → "Add Clergy"
3. Fill in:
   - Name: "Rev. Your Name"
   - Position: "Priest"
   - Bio: "Optional biography"
   - Photo: Upload image (optional)
4. Click "Save"

### 9.2 Add Event
1. Go to http://localhost:8000/admin
2. Click "Core" → "Events" → "Add Event"
3. Fill in:
   - Title: "Event Name"
   - Description: "Event details"
   - Event type: Choose type
   - Date: Set date and time
   - Location: "Church or other venue"
4. Click "Save"

### 9.3 Add Sermon
1. Go to http://localhost:8000/admin
2. Click "Core" → "Sermons" → "Add Sermon"
3. Fill in:
   - Title: "Sermon Title"
   - Description: "Sermon content"
   - Preacher: Select or create
   - Bible reference: e.g., "John 3:16"
   - Date preached: Set date
   - Audio/Video (optional)
4. Click "Save"

---

## 🛠️ Useful Commands

```bash
# Create database backup
python manage.py dumpdata > backup.json

# Restore from backup
python manage.py loaddata backup.json

# Clear all data (CAREFUL!)
python manage.py flush

# Create new Django app
python manage.py startapp app_name

# Check for issues
python manage.py check

# View database queries (debug mode)
python manage.py shell
```

---

## 🚨 Troubleshooting

### Problem: "Python is not installed"
**Solution**: 
- Download from https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during install
- Restart terminal

### Problem: "No module named django"
**Solution**:
```bash
pip install -r requirements.txt
```

### Problem: "Port 8000 is already in use"
**Solution**:
```bash
python manage.py runserver 8001
# Or kill the process using port 8000
```

### Problem: "Database locked"
**Solution**:
```bash
# Delete the database file
del db.sqlite3

# Run migrations again
python manage.py migrate
python manage.py seed_data
```

### Problem: "M-Pesa not working"
**Solution**:
1. Verify Consumer Key/Secret are correct
2. Check till number is in admin panel
3. For production, update CALLBACK_URL
4. Test in Sandbox mode first

### Problem: "Static files not loading"
**Solution**:
```bash
python manage.py collectstatic
```

---

## 📚 Next Steps

1. **Customize Theme**
   - Edit `static/css/style.css`
   - Modify template colors and fonts

2. **Add Church Logo**
   - Go to Admin → Parish Information
   - Upload your church logo

3. **Setup Email** (Optional)
   - Add email configuration in settings.py
   - Enable contact form email notifications

4. **Go Live**
   - Get a domain name
   - Deploy to production server (see DEPLOYMENT.md)
   - Update ALLOWED_HOSTS in settings.py
   - Set DEBUG = False

5. **Get M-Pesa Production**
   - After sandbox testing
   - Go through ​Safaricom approval process
   - Update MPESA_LIVE_URL in settings

---

## 📞 API Quick Reference

### List All Sermons
```
GET /api/sermons/
```

### Get Single Sermon
```
GET /api/sermons/1/
```

### List Events
```
GET /api/events/
```

### Get Donation Types
```
GET /api/payments/donation-types/
```

### Create Donation
```
POST /api/payments/donations/
{
    "donation_type": "tithe",
    "amount": "1000",
    "donor_name": "John Doe",
    "donor_phone": "254712345678",
    "payment_method": 1
}
```

### Initiate M-Pesa Payment
```
POST /api/payments/mpesa-transactions/initiate_payment/
{
    "amount": 100,
    "phone_number": "254712345678",
    "till_number": "174379",
    "donation_type": "tithe",
    "donor_name": "John Doe"
}
```

---

## 🎓 Learning Resources

- **Django Documentation**: https://docs.djangoproject.com/
- **Django REST Framework**: https://www.django-rest-framework.org/
- **M-Pesa API**: https://developer.safaricom.co.ke/
- **Python Documentation**: https://docs.python.org/3/

---

## 📋 Checklist

**Installation**
- [ ] Python installed
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Database migrated
- [ ] Superuser created
- [ ] Sample data loaded
- [ ] Server running

**Configuration**
- [ ] M-Pesa credentials added
- [ ] Till numbers configured
- [ ] Donation types created
- [ ] Payment methods set up

**Testing**
- [ ] Website loads
- [ ] Admin panel works
- [ ] API endpoints accessible
- [ ] Payment system tested

**Customization**
- [ ] Logo uploaded
- [ ] Content added
- [ ] Theme customized
- [ ] Email configured (optional)

---

## ✨ You're All Set!

Your church website with payment system is now ready to use. Start by:

1. Logging into admin at http://localhost:8000/admin
2. Adding your church information
3. Adding clergy, events, and sermons
4. Inviting members to make donations
5. Monitoring donations and reports

**Need help?** Check the README.md or QUICKSTART.md files for more information!

---

**Last Updated**: 2024
**Version**: 1.0.0
