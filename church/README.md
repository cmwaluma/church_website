# ACK St. Agnes Zebra Parish - Django Backend

A comprehensive Django-based backend for the church website with integrated payment system for donations, tithes, and offerings through M-Pesa and other payment methods.

## Features

### Core Features
- **Clergy Management**: Store and display church leadership information
- **Sermon Management**: Upload and manage sermons with audio/video support
- **Event Management**: Create and manage parish events
- **Family/Member Management**: Track church members and families
- **Announcements**: Display latest church announcements
- **Contact Management**: Receive and manage contact form submissions

### Payment System
- **Multiple Payment Methods**: M-Pesa, Bank Transfer, Cash, Check
- **Donation Types**: Tithe, Offering, Special Offering, General Donation, Building Fund, Welfare, Outreach
- **Till Numbers**: Configure different till numbers for different donation types
- **Payment Tracking**: Track all donations with status and receipts
- **M-Pesa Integration**: Direct M-Pesa STK push integration (Sandbox mode)
- **Donation Reports**: Generate donation statistics and reports

### API Endpoints
- REST API for all resources
- Comprehensive admin panel
- API documentation

## Project Structure

```
church_project/
├── church/                 # Main project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   ├── views.py
│   └── __init__.py
├── core/                   # Core church functionality
│   ├── models.py           # Parish, Clergy, Sermon, Event, etc.
│   ├── views.py            # API views
│   ├── views_templates.py  # Template views
│   ├── serializers.py      # REST serializers
│   ├── urls.py            # API URLs
│   ├── admin.py           # Admin customization
│   ├── apps.py
│   └── migrations/
├── payments/               # Payment management
│   ├── models.py           # Payment, Donation, MpesaTransaction models
│   ├── views.py            # Payment API views
│   ├── serializers.py      # Payment serializers
│   ├── urls.py            # Payment URLs
│   ├── admin.py           # Payment admin
│   ├── apps.py
│   └── migrations/
├── templates/              # HTML templates
│   ├── base.html          # Base template
│   ├── core/              # Core templates
│   │   ├── index.html
│   │   ├── clergy.html
│   │   ├── sermons.html
│   │   ├── events.html
│   │   ├── contact.html
│   │   └── ...
│   └── payments/          # Payment templates
│       └── donation.html
├── static/                # Static files (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── images/
├── manage.py
└── requirements.txt
```

## Installation & Setup

### 1. Prerequisites
- Python 3.8+
- pip (Python package manager)
- Virtual environment (venv or virtualenv)

### 2. Clone/Download the Project
```bash
cd church_project
```

### 3. Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Create `.env` File (Optional - for production)
Create a `.env` file in the project root:
```
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@localhost:5432/church_db

# M-Pesa Configuration
MPESA_CONSUMER_KEY=your-consumer-key
MPESA_CONSUMER_SECRET=your-consumer-secret
MPESA_BUSINESS_SHORTCODE=174379
MPESA_PASSKEY=bfb279f9ba9b9d405b00981c0815e9d5d3d5fdf31
```

### 6. Database Migrations
```bash
# Apply migrations
python manage.py migrate

# Create superuser for admin panel
python manage.py createsuperuser
```

### 7. Configure M-Pesa (Important!)
To enable M-Pesa payments:

1. Go to https://developer.safaricom.co.ke/
2. Create an account and log in
3. Create a new app
4. Get your Consumer Key and Consumer Secret
5. Update settings.py with your credentials:
   ```python
   PAYMENT_CONFIG = {
       'MPESA_CONSUMER_KEY': 'your-key',
       'MPESA_CONSUMER_SECRET': 'your-secret',
       'MPESA_BUSINESS_SHORTCODE': '174379',  # or your own
       'MPESA_PASSKEY': 'your-passkey',
       'CALLBACK_URL': 'https://yourdomain.com/api/payments/mpesa-callback/',
   }
   ```

### 8. Setup till numbers in Admin Panel
- Run: `python manage.py runserver`
- Go to: http://localhost:8000/admin
- Login with your superuser credentials
- Go to **Payments > Payment Methods**
- Add payment methods with till numbers:
  - Till for Tithes: 174379
  - Till for Offerings: 174379
  - Till for Donations: 174379
  - (You can use different till numbers or same for all)

### 9. Create Sample Data
```bash
python manage.py shell

# In the Django shell
from core.models import DonationType
from payments.models import PaymentMethod

# Create donation types
DonationType.objects.create(name='tithe', description='10% of your income')
DonationType.objects.create(name='offering', description='Voluntary offering')
DonationType.objects.create(name='donation', description='General donation')

# Create payment methods
PaymentMethod.objects.create(
    name='Tithes & Offerings',
    method_type='mpesa',
    till_number='174379'
)

exit()
```

### 10. Run Development Server
```bash
python manage.py runserver
```

Visit: http://localhost:8000

## Admin Panel

Access the admin panel at: http://localhost:8000/admin

### Available Admin Sections:
1. **Parish Information** - Update church details
2. **Clergy** - Manage clergy members
3. **Sermons** - Manage sermons and audio/video
4. **Events** - Create and manage events
5. **Family Members** - Manage church members
6. **Families** - Manage family units
7. **Announcements** - Create announcements
8. **Contact Messages** - View contact form submissions
9. **Payment Methods** - Configure till numbers and payment options
10. **Donation Types** - Create donation types
11. **Donations** - Track all donations
12. **M-Pesa Transactions** - Monitor M-Pesa transactions
13. **Donation Reports** - View donation statistics

## API Documentation

### Core API Endpoints

**Clergy**
- GET `/api/clergy/` - List all clergy
- GET `/api/clergy/{id}/` - Get clergy details

**Sermons**
- GET `/api/sermons/` - List all sermons
- GET `/api/sermons/{id}/` - Get sermon details
- POST `/api/sermons/{id}/increment_views/` - Increment view count
- GET `/api/sermons/featured/` - Get featured sermons

**Events**
- GET `/api/events/` - List all events
- GET `/api/events/{id}/` - Get event details
- GET `/api/events/upcoming/` - Get upcoming events
- GET `/api/events/featured/` - Get featured events

**Announcements**
- GET `/api/announcements/` - List announcements
- GET `/api/announcements/{id}/` - Get announcement details

**Contacts**
- GET `/api/contacts/` - List contacts
- POST `/api/contacts/` - Create contact message
- GET `/api/contacts/unread/` - Get unread messages
- POST `/api/contacts/{id}/mark_as_read/` - Mark as read

### Payment API Endpoints

**Payment Methods**
- GET `/api/payments/payment-methods/` - List payment methods

**Donation Types**
- GET `/api/payments/donation-types/` - List donation types

**Donations**
- GET `/api/payments/donations/` - List donations
- POST `/api/payments/donations/` - Create donation
- GET `/api/payments/donations/recent_donations/` - Get recent donations
- GET `/api/payments/donations/statistics/` - Get donation statistics
- GET `/api/payments/donations/by_type/` - Get donations by type

**M-Pesa**
- POST `/api/payments/mpesa-transactions/initiate_payment/` - Initiate M-Pesa payment
- POST `/api/payments/mpesa-callback/` - M-Pesa callback endpoint (automatic)

**Reports**
- GET `/api/payments/donation-reports/` - List reports
- GET `/api/payments/donation-reports/summary_by_type/` - Summary by donation type

## Donation Flow (M-Pesa)

1. **User initiates donation** → Selects amount, donation type, payment method
2. **System creates donation record** → Status: "pending"
3. **API calls M-Pesa** → Sends STK push to phone
4. **User enters M-Pesa PIN** → Completes payment
5. **M-Pesa confirms payment** → Calls callback URL
6. **System updates donation** → Status: "completed", receipt generated
7. **User receives confirmation** → Email/SMS with receipt

## Frontend Pages

- **Home** (`/`) - Landing page with announcements and upcoming events
- **Clergy** (`/clergy/`) - List of clergy members
- **Sermons** (`/sermons/`) - Sermon list with audio/video
- **Sermon Detail** (`/sermon/<id>/`) - Full sermon page
- **Events** (`/events/`) - List of parish events
- **Event Detail** (`/event/<id>/`) - Event details page
- **Families** (`/families/`) - Church families/members
- **Donate** (`/donate/`) - Donation form
- **Contact** (`/contact/`) - Contact form
- **Admin** (`/admin/`) - Admin panel

## Configuration

### Settings File Variables

**M-Pesa Settings (in `church/settings.py`)**
```python
PAYMENT_CONFIG = {
    'MPESA_SANDBOX_URL': 'https://sandbox.safaricom.co.ke',
    'MPESA_CONSUMER_KEY': 'your-key',
    'MPESA_CONSUMER_SECRET': 'your-secret',
    'MPESA_BUSINESS_SHORTCODE': '174379',
    'MPESA_PASSKEY': 'passkey',
    'CALLBACK_URL': 'http://your-domain.com/api/payments/mpesa-callback/',
}
```

### Database

The project uses SQLite by default (for development). For production, use PostgreSQL:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'church_db',
        'USER': 'church_user',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Deploy to Production

### Using Gunicorn and Nginx

1. Install Gunicorn: `pip install gunicorn`
2. Create service file and use supervisor/systemd
3. Configure Nginx as reverse proxy
4. Set DEBUG = False in settings
5. Collect static files: `python manage.py collectstatic`
6. Use environment variables for secrets

## Troubleshooting

### M-Pesa Integration Issues
- Ensure Consumer Key and Secret are correct
- Check till number is properly configured
- Verify callback URL is accessible
- Check logs in admin panel

### Database Errors
- Run migrations: `python manage.py migrate`
- Check database connection
- Ensure proper permissions on database

### Static Files Not Loading
- Run: `python manage.py collectstatic`
- Check `STATIC_ROOT` and `STATIC_URL` settings

## Support & Contributing

For issues or questions:
1. Check the Django settings
2. Review M-Pesa API documentation
3. Check application logs
4. Contact your administrator

## License

This project is open source and available under the MIT License.

## Changelog

### Version 1.0.0 (Initial Release)
- Complete Django backend setup
- M-Pesa payment integration
- REST API for all resources
- Admin panel customization
- Frontend templates
- Donation management system
