# 📁 Django Project File Organization

## Project Structure After Reorganization

```
church_project/
├── church/                          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── wsgi.py
│   └── __init__.py
│
├── core/                            # Core app (Church management)
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── admin.py
│   ├── urls.py
│   ├── apps.py
│   ├── migrations/
│   └── __init__.py
│
├── payments/                        # Payments app (M-Pesa integration)
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── admin.py
│   ├── urls.py
│   ├── apps.py
│   ├── migrations/
│   └── __init__.py
│
├── templates/                       # 🎨 HTML Templates
│   ├── base.html                   # Master template
│   ├── index.html                  # Home page (MOVED FROM ROOT)
│   ├── events.html                 # Events page (MOVED FROM ROOT)
│   ├── families.html               # Families page (MOVED FROM ROOT)
│   ├── seremons.html               # Sermons page (MOVED FROM ROOT)
│   ├── core/                       # Core app templates
│   │   ├── clergy.html
│   │   ├── sermon_detail.html
│   │   ├── event_detail.html
│   │   └── contact.html
│   └── payments/                   # Payments app templates
│       └── donation.html
│
├── static/                         # 📦 Static Files
│   ├── css/                        # Stylesheets
│   │   └── style.css              # Main CSS (MOVED FROM ROOT)
│   │
│   ├── js/                         # JavaScript Files (MOVED FROM ROOT)
│   │   ├── app.js
│   │   ├── jquery-1.11.1.min.js
│   │   ├── jquery-1.11.1.min.map
│   │   ├── plugins.js
│   │   ├── ie-support/
│   │   │   ├── html5.js
│   │   │   ├── pie.htc
│   │   │   └── respond.js
│   │   └── min/
│   │       ├── app-min.js
│   │       └── plugins-min.js
│   │
│   ├── fonts/                      # Web Fonts (MOVED FROM ROOT)
│   │   ├── font-awesome.min.css
│   │   ├── fontawesome-webfont.eot
│   │   ├── fontawesome-webfont.svg
│   │   ├── fontawesome-webfont.ttf
│   │   ├── fontawesome-webfont.woff
│   │   ├── FontAwesome.otf
│   │   ├── novecento-font.css
│   │   ├── Novecentosanswide-*.woff2
│   │   ├── Novecentosanswide-*.woff
│   │   ├── Novecentosanswide-*.ttf
│   │   ├── Novecentosanswide-*.svg
│   │   ├── Novecentosanswide-*.eot
│   │   └── Licenses/
│   │
│   └── images/                     # Images (MOVED FROM ROOT)
│       ├── arrow.png
│       ├── family-*.jpg
│       ├── gallery-thumb-*.jpg
│       ├── news-thumb-*.jpg
│       ├── page-head-*.jpg
│       ├── slide-*.jpg
│       ├── icon-*.png
│       ├── logo.png
│       ├── pagination*.png
│       ├── thumb-*.jpg
│       ├── button-bg*.png
│       ├── bullet*.png
│       └── ... (50+ image files)
│
├── media/                          # User uploads (regenerated on first run)
│
├── venv/                           # Virtual environment
│
├── manage.py                       # Django management utility
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment configuration template
├── .gitignore                      # Git ignore rules
├── LICENSE                         # MIT License
├── README.md                       # Project documentation
├── QUICKSTART.md                   # Quick start guide
├── INSTALLATION_GUIDE.md           # Installation instructions
├── API_DOCUMENTATION.md            # API reference
├── SETUP.md                        # Configuration guide
├── PACKAGE.md                      # Product description
└── PRODUCTION_CHECKLIST.md         # Production checklist
```

## What Was Reorganized

### ✅ HTML Templates Moved to `templates/`
| File | Original Location | New Location | Purpose |
|------|-------------------|--------------|---------|
| index.html | `/true_church/` | `templates/` | Homepage |
| events.html | `/true_church/` | `templates/` | Events listing |
| families.html | `/true_church/` | `templates/` | Family directory |
| seremons.html | `/true_church/` | `templates/` | Sermon library |

### ✅ CSS Files Moved to `static/css/`
| File | Original Location | New Location | Purpose |
|------|-------------------|--------------|---------|
| style.css | `/true_church/` | `static/css/` | Main stylesheet |

### ✅ JavaScript Files Moved to `static/js/`
| Files | Original Location | New Location | Purpose |
|-------|-------------------|--------------|---------|
| app.js, jquery-1.11.1.min.js, plugins.js | `/true_church/js/` | `static/js/` | Frontend logic |
| ie-support/ | `/true_church/js/` | `static/js/` | IE compatibility |
| min/ | `/true_church/js/` | `static/js/` | Minified versions |

### ✅ Fonts Moved to `static/fonts/`
| Files | Original Location | New Location | Purpose |
|-------|-------------------|--------------|---------|
| Font Awesome fonts | `/true_church/fonts/` | `static/fonts/` | Icon font |
| Novecento fonts | `/true_church/fonts/` | `static/fonts/` | Custom fonts |
| 40+ font files | `/true_church/fonts/` | `static/fonts/` | Web font formats |

### ✅ Images Moved to `static/images/`
| Files | Original Location | New Location | Purpose |
|-------|-------------------|--------------|---------|
| 50+ images | `/true_church/images/` | `static/images/` | Website assets |
| *.jpg, *.png | `/true_church/images/` | `static/images/` | Photo and icons |

---

## Django Static Files Best Practices Applied

✅ **Templates**: All HTML in `templates/` folder with app-specific subfolders  
✅ **CSS**: All stylesheets in `static/css/`  
✅ **JavaScript**: All scripts in `static/js/` with organization  
✅ **Fonts**: All web fonts in `static/fonts/`  
✅ **Images**: All assets in `static/images/`  
✅ **Media**: User uploads will go to `media/` when users upload files  

## Next Steps

After this organization, remember to:

1. **Run Django Migrations**: `python manage.py migrate`
2. **Collect Static Files**: `python manage.py collectstatic --noinput`
3. **Test Templates**: Ensure all template tags work with new paths
4. **Update URLs**: All internal links should use Django's `{% static %}` template tag

## Example Template Usage

```html
<!-- Link CSS -->
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}">

<!-- Link JavaScript -->
<script src="{% static 'js/app.js' %}"></script>

<!-- Link Images -->
<img src="{% static 'images/logo.png' %}" alt="Logo">

<!-- Link Fonts -->
<link rel="stylesheet" href="{% static 'fonts/font-awesome.min.css' %}">
```

---

✅ **Your project is now properly organized according to Django conventions!**
