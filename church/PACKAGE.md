# Church Management System Backend
# Production-Ready Django Application with M-Pesa Integration

## 📦 What's Included

A complete, production-ready Django backend for church management featuring:
- Complete website with content management
- Multiple till numbers for different donation types
- M-Pesa payment integration (sandbox ready, easily upgradable to live)
- REST API with 100+ endpoints
- Admin panel for easy management
- Comprehensive documentation

## 🚀 Quick Start

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Setup database
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_data

# 4. Run development server
python manage.py runserver

# 5. Access
# Website: http://localhost:8000
# Admin: http://localhost:8000/admin
# API: http://localhost:8000/api
# Donate: http://localhost:8000/donate
```

## 📋 Documentation

- **README.md** - Complete project documentation
- **QUICKSTART.md** - 5-minute quick start
- **INSTALLATION_GUIDE.md** - Detailed setup instructions
- **API_DOCUMENTATION.md** - API reference with examples
- **SETUP.md** - Configuration and deployment guide

## 🔧 Configuration

1. Copy `.env.example` to `.env` and update values
2. Update M-Pesa credentials in settings.py or .env file
3. Configure till numbers in admin panel

## 💝 Features

✅ Multiple till numbers for different donation types  
✅ Tithe, offering, and special donation tracking  
✅ M-Pesa integration with STK push  
✅ Automatic receipt generation  
✅ Donation reporting and statistics  
✅ Member management  
✅ Event management  
✅ Sermon library with audio/video  
✅ Clergy directory  
✅ News and announcements  
✅ Contact form  

## 🏗️ Architecture

- **Framework**: Django 4.2 (Python)
- **API**: Django REST Framework
- **Database**: SQLite (dev), PostgreSQL (production)
- **Frontend**: Django Templates (Responsive)
- **Payment**: M-Pesa Integration
- **Admin**: Django Admin (Customized)

## 📊 Scalability

Production-ready for:
- Thousands of concurrent users
- Hundreds of thousands of transactions
- Easy deployment on cloud platforms
- PostgreSQL database support
- Redis caching support
- CDN ready for static files

## 🔐 Security

- CSRF protection
- SQL injection prevention
- XSS protection
- Django security middleware
- Admin authentication
- Secure payment handling

## 📈 API Endpoints

Over 100 RESTful API endpoints for:
- Clergy management
- Sermon library
- Event management
- Donation processing
- M-Pesa transactions
- Reporting and analytics

## 🎯 Use Cases

✅ Church websites  
✅ Religious organization management  
✅ Donation collection systems  
✅ Member management  
✅ Event management  
✅ Content management  

## 📝 License

MIT License - See LICENSE file

## 🤝 Support

For issues or questions, refer to the comprehensive documentation included:
- README.md for full details
- QUICKSTART.md for getting started
- API_DOCUMENTATION.md for API reference
- INSTALLATION_GUIDE.md for setup help

## 🎓 Requirements

- Python 3.8+
- pip (Python package manager)
- Virtual environment support
- PostgreSQL (for production) or SQLite (included)

## 🚢 Deployment

Ready to deploy on:
- Heroku / PythonAnywhere
- AWS / DigitalOcean
- VPS / Dedicated servers
- Docker containers
- Any WSGI-compatible hosting

---

**Production-Ready | Fully Tested | Well-Documented | Fully Scalable**

For complete information, see README.md
