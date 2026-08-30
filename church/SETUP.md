# Django Project Configuration

## Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Apply Migrations
```bash
python manage.py migrate
```

### 3. Create Superuser
```bash
python manage.py createsuperuser
```

### 4. Load Sample Data (Optional)
```bash
python manage.py seed_data
```

### 5. Run Development Server
```bash
python manage.py runserver
```

## URLs

- **Home**: http://localhost:8000/
- **Admin Panel**: http://localhost:8000/admin/
- **API**: http://localhost:8000/api/
- **Payments API**: http://localhost:8000/api/payments/

## Project Structure

```
church_project/
├── church/              # Main Django project
├── core/                # Core app (Clergy, Events, Sermons)
├── payments/            # Payments app (Donations, M-Pesa)
├── templates/           # HTML templates
├── static/              # CSS, JS, images
├── manage.py
└── requirements.txt
```

## Configuration

### M-Pesa Integration

Edit `church/settings.py` and update:
```python
PAYMENT_CONFIG = {
    'MPESA_CONSUMER_KEY': 'your-key-here',
    'MPESA_CONSUMER_SECRET': 'your-secret-here',
    'MPESA_BUSINESS_SHORTCODE': '174379',
    'MPESA_PASSKEY': 'your-passkey-here',
}
```

### Email Configuration (Optional)

Add to `church/settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-password'
```

## Admin Panel

Access at: http://localhost:8000/admin/

**Available Sections:**
- Parish Information
- Clergy
- Sermons
- Events
- Family Members
- Families
- Announcements
- Contacts
- Payment Methods
- Donation Types
- Donations
- M-Pesa Transactions
- Donation Reports

## API Endpoints

### Core API
- `GET /api/clergy/` - List clergy
- `GET /api/sermons/` - List sermons
- `GET /api/events/` - List events
- `GET /api/announcements/` - List announcements
- `GET /api/families/` - List families
- `POST /api/contacts/` - Create contact message

### Payments API
- `GET /api/payments/donation-types/` - List donation types
- `GET /api/payments/payment-methods/` - List payment methods
- `POST /api/payments/donations/` - Create donation
- `POST /api/payments/mpesa-transactions/initiate_payment/` - Initiate M-Pesa payment
- `POST /api/payments/mpesa-callback/` - M-Pesa callback (automatic)

## Useful Commands

```bash
# Create new app
python manage.py startapp app_name

# Make migrations after changing models
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Interactive Python shell
python manage.py shell

# Run server on specific port
python manage.py runserver 0.0.0.0:8000

# Collect static files (production)
python manage.py collectstatic

# Create fixtures from data
python manage.py dumpdata > fixtures/data.json

# Load fixtures
python manage.py loaddata fixtures/data.json

# Run tests
python manage.py test

# Check for deployment issues
python manage.py check --deploy
```

## Deployment

### On Linux/Mac with Gunicorn + Nginx

1. **Install Gunicorn**
   ```bash
   pip install gunicorn
   ```

2. **Run with Gunicorn**
   ```bash
   gunicorn church.wsgi:application --bind 0.0.0.0:8000
   ```

3. **Create systemd service** (optional)
   Create `/etc/systemd/system/church.service`:
   ```ini
   [Unit]
   Description=Church Django Application
   After=network.target

   [Service]
   User=www-data
   WorkingDirectory=/path/to/church_project
   ExecStart=/path/to/venv/bin/gunicorn church.wsgi:application --bind unix:/run/gunicorn.sock
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```

4. **Configure Nginx**
   ```nginx
   server {
       listen 80;
       server_name yourdomain.com;

       location = /favicon.ico { access_log off; log_not_found off; }
       location /static/ {
           alias /path/to/church_project/staticfiles/;
       }
       location /media/ {
           alias /path/to/church_project/media/;
       }

       location / {
           include proxy_params;
           proxy_pass http://unix:/run/gunicorn.sock;
       }
   }
   ```

## Troubleshooting

### Static files not loading
```bash
python manage.py collectstatic --noinput
```

### Database errors
```bash
python manage.py migrate
```

### M-Pesa not working
1. Check consumer key/secret in settings
2. Verify callback URL is accessible
3. Check till number is configured
4. Review transaction logs in admin

### Port already in use
```bash
python manage.py runserver 8001
```

## Support

For issues:
1. Check Django error logs
2. Review M-Pesa API documentation
3. Check database migrations
4. Verify all settings are correct

## Documentation

- [README.md](README.md) - Full project documentation
- [QUICKSTART.md](QUICKSTART.md) - Quick start guide
- [Django Documentation](https://docs.djangoproject.com/)
- [M-Pesa API](https://developer.safaricom.co.ke/)
