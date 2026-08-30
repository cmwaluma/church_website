# Quick Start Guide

## First Time Setup (5 minutes)

### 1. Install Python Requirements
```bash
pip install -r requirements.txt
```

### 2. Setup Database
```bash
python manage.py migrate
python manage.py createsuperuser
```

### 3. Create Sample Data
```bash
python manage.py shell
```

Then run this in the shell:
```python
from core.models import DonationType, ParishInfo
from payments.models import PaymentMethod, DonationType as DType

# Create Parish Info
ParishInfo.objects.create(
    name='ACK St. Agnes Zebra Parish',
    description='A vibrant Anglican Church community',
    email='info@stakagneszebra.org',
    phone='+254712345678',
    address='Zebra, Nairobi'
)

# Create Donation Types
DType.objects.get_or_create(name='tithe', defaults={'description': '10% of your income'})
DType.objects.get_or_create(name='offering', defaults={'description': 'Voluntary offering'})
DType.objects.get_or_create(name='donation', defaults={'description': 'General donation'})

# Create Payment Method
PaymentMethod.objects.create(
    name='Tithes & Offerings',
    method_type='mpesa',
    till_number='174379',
    description='M-Pesa till for tithes and offerings'
)

exit()
```

### 4. Run Development Server
```bash
python manage.py runserver
```

### 5. Access the Application
- **Website**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **API**: http://localhost:8000/api/

## Key Features to Try

1. **Add Clergy**: Go to Admin → Clergy → Add
2. **Create Event**: Go to Admin → Events → Add
3. **Upload Sermon**: Go to Admin → Sermons → Add
4. **Test Donation**: Go to http://localhost:8000/donate/

## M-Pesa Setup

To enable M-Pesa payments:
1. Go to https://developer.safaricom.co.ke/
2. Create an app and get Consumer Key/Secret
3. Update in `church/settings.py` under `PAYMENT_CONFIG`
4. Go to Admin → Payment Methods and add till numbers

## File Organization

- **Templates**: `templates/` - All HTML files
- **Static**: `static/` - CSS, JS, images
- **Database**: `db.sqlite3` - Development database
- **Admin**: `http://localhost:8000/admin/` - Manage everything
- **API**: `http://localhost:8000/api/` - REST API

## Common Commands

```bash
# Create superuser
python manage.py createsuperuser

# Make migrations after model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create shell
python manage.py shell

# Collect static files (production)
python manage.py collectstatic

# Run tests
python manage.py test
```

## Next Steps

1. Add your church logo in Admin → Parish Information
2. Add clergy members in Admin → Clergy
3. Create announcements in Admin → Announcements
4. Add upcoming events in Admin → Events
5. Configure M-Pesa till numbers
6. Customize HTML templates in `templates/` folder
7. Update CSS styling in `static/css/` folder

## Support

- Check `README.md` for full documentation
- Check Django error logs for issues
- Verify M-Pesa credentials are correct
- Ensure database is properly migrated
