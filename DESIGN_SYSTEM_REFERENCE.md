# 🎨 DESIGN SYSTEM & QUICK REFERENCE

## Color Palette

```
PRIMARY NAVY (Deep Blue)
#0D1B2A ████████████ Navy Dark
Used for: Text, headers, backgrounds

NAVY LIGHT (Secondary)
#1B263B ████████████ Navy Light
Used for: Card backgrounds, overlays

GOLD (Primary Accent)
#D4AF37 ████████████ Gold
Used for: Buttons, highlights, badges

GOLD WARM (Secondary Accent)
#C5A059 ████████████ Gold Warm
Used for: Accents, hover states

WHITE OPACITY Variants:
rgba(255,255,255,0.05)  ████ Very subtle
rgba(255,255,255,0.1)   ████ Subtle
rgba(255,255,255,0.15)  ████ Medium
rgba(255,255,255,0.2)   ████ Bold
```

---

## Typography

### Serif Fonts (Elegant, Headings)
```
font-family: 'Cinzel', 'Cormorant Garamond', serif;
Sizes: 2.5rem → 3.5rem for headings
Weight: 400, 600, 700
Usage: .serif-font class
```

### Sans-serif Fonts (Clean, Body)
```
font-family: 'Inter', 'Plus Jakarta Sans', sans-serif;
Sizes: 0.9rem → 1.2rem for body
Weight: 300, 400, 500, 600, 700
Usage: .sans-font class
```

### Responsive Typography
```css
font-size: clamp(min, preferred, max);
Examples:
- Title: clamp(2rem, 8vw, 3.5rem)
- Subtitle: clamp(1rem, 3vw, 1.3rem)
- Body: clamp(0.9rem, 2vw, 1rem)
```

---

## Component Library

### GLASS CARDS
```html
<div class="glass-card">
    <!-- Content -->
</div>
```
- `backdrop-filter: blur(16px)`
- RGBA background with opacity
- Smooth hover lift effect
- Used on: Clergy, Events, Announcements, etc.

### BUTTONS
```html
<!-- Primary (Gold) -->
<a href="#" class="button">Click Me</a>

<!-- Secondary (Outline) -->
<a href="#" class="button btn-secondary">Click Me</a>

<!-- With Icon -->
<a href="#" class="button">
    <i class="fa fa-icon"></i> Text
</a>
```

### FORMS
```html
<div class="modern-form-group">
    <input type="text" class="modern-input" placeholder="Name">
    <textarea class="modern-textarea" placeholder="Message"></textarea>
</div>
<button type="submit" class="button">Submit</button>
```

### SECTIONS
```html
<section class="section-premium">
    <div class="container">
        <h2 class="section-title serif-font">Title</h2>
        <p class="section-subtitle sans-font">Subtitle</p>
        <!-- Content grid -->
    </div>
</section>
```

### HERO SECTIONS
```html
<div class="hero-premium">
    <div class="hero-background"></div>
    <div class="hero-content">
        <h1 class="hero-title serif-font">Title</h1>
        <p class="hero-subtitle sans-font">Subtitle</p>
    </div>
</div>
```

---

## CSS Grid Patterns

### Auto-fit Grid (Cards)
```css
display: grid;
grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
gap: 30px;
```
- Desktop: 3-4 columns
- Tablet: 2 columns
- Mobile: 1 column

### 2-Column Layout
```css
display: grid;
grid-template-columns: 1fr 300px;
gap: 30px;

@media (max-width: 1024px) {
    grid-template-columns: 1fr;
}
```

### Full Width Sections
```html
<div class="fullwidth-block">
    <div class="container">
        <!-- Content max-width limited by container -->
    </div>
</div>
```

---

## Animation Effects

### Fade In Up
```css
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}
animation: fadeInUp 0.6s ease-out;
```

### Hover Lift
```css
transition: transform 0.3s ease, box-shadow 0.3s ease;
:hover {
    transform: translateY(-8px);
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.15);
}
```

### Smooth Scroll
```css
scroll-behavior: smooth;
```

### Live Indicator Pulse
```css
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}
animation: pulse 2s infinite;
```

---

## Spacing System

### Margin Utilities
```
mt-0, mt-1, mt-2, mt-3, mt-4, mt-5  (top)
mb-0, mb-1, mb-2, mb-3, mb-4, mb-5  (bottom)
```

### Padding Utilities
```
px-2, px-3, px-4  (horizontal)
py-2, py-3, py-4  (vertical)
```

### Container
```
.container { max-width: 1200px; margin: 0 auto; }
```

---

## Navigation Structure

### URL Naming Convention
```python
'home'              → /
'clergy'            → /clergy/
'sermons'           → /sermons/
'sermon-detail'     → /sermon/<id>/
'events'            → /events/
'event-detail'      → /event/<id>/
'families'          → /families/
'contact'           → /contact/
'donation'          → /donate/
```

### Usage in Templates
```django
{% url 'home' %}
{% url 'clergy' %}
{% url 'sermon-detail' sermon.id %}
{% url 'event-detail' event.id %}
```

---

## Responsive Breakpoints

```css
/* Desktop First (adjust down) */
@media (max-width: 1024px) {
    /* Tablet adjustments */
}

@media (max-width: 640px) {
    /* Mobile adjustments */
}

@media (max-width: 480px) {
    /* Extra small adjustments */
}
```

### Typical Changes:
- **1024px**: 3-col → 2-col grids
- **640px**: 2-col → 1-col, reduce font sizes
- **480px**: Larger touch targets, stack elements

---

## Accessibility Features

### Keyboard Navigation
```
Tab         → Navigate to next element
Shift+Tab   → Navigate to previous element
Enter       → Activate button/link
Esc         → Close mobile menu
```

### Focus Styles
```css
:focus-visible {
    outline: 2px solid var(--gold);
    outline-offset: 2px;
}
```

### Semantic HTML
```html
<nav>        <!-- Navigation -->
<main>       <!-- Main content -->
<section>    <!-- Content sections -->
<article>    <!-- Articles/posts -->
<aside>      <!-- Sidebar -->
<footer>     <!-- Footer -->
```

---

## Icon Library (Font Awesome)

### Common Icons Used
```
fa fa-home              Home
fa fa-users             People/Clergy
fa fa-calendar          Events/Dates
fa fa-book              Sermons/Content
fa fa-envelope          Email
fa fa-phone             Phone
fa fa-map-marker        Location
fa fa-heart             Love/Giving
fa fa-cross             Religion/Faith
fa fa-play-circle       Video/Media
fa fa-music             Choir/Music
fa fa-bars              Menu
fa fa-times             Close
```

---

## Page Template Structure

```django
{% extends 'base.html' %}
{% load static %}

{% block title %}Page Title | ACK St. Agnes Zebra Parish{% endblock %}

{% block content %}
<main class="main-content">
    <!-- Hero Section (optional) -->
    <div class="page-head hero-premium">
        <h1 class="page-title">Title</h1>
    </div>
    
    <!-- Content Section -->
    <div class="fullwidth-block">
        <div class="container">
            <h2 class="section-title">Section Title</h2>
            <!-- Grid of items -->
            <div class="section-grid">
                <div class="glass-card"><!-- Card --></div>
                <div class="glass-card"><!-- Card --></div>
            </div>
        </div>
    </div>
</main>
{% endblock %}
```

---

## Quick Copy-Paste Components

### Hero Section
```html
<div class="hero-premium" style="background: linear-gradient(135deg, rgba(13, 27, 42, 0.9) 0%, rgba(27, 38, 59, 0.9) 100%), url('{% static 'images/bg.jpg' %}') center/cover;">
    <div class="container">
        <h1 class="page-title">Title</h1>
        <p class="hero-subtitle">Subtitle</p>
    </div>
</div>
```

### Card Grid
```html
<div class="section-grid">
    {% for item in items %}
    <div class="glass-card">
        <h3 class="serif-font">{{ item.title }}</h3>
        <p class="sans-font">{{ item.description }}</p>
    </div>
    {% endfor %}
</div>
```

### Contact Info
```html
<p><i class="fa fa-envelope"></i> Email: info@church.org</p>
<p><i class="fa fa-phone"></i> Phone: +254 712 123 456</p>
<p><i class="fa fa-map-marker"></i> Address: City, Country</p>
```

### CTA Button Group
```html
<div class="hero-actions">
    <a href="#" class="button primary-btn">Primary Action</a>
    <a href="#" class="button secondary-btn">Secondary Action</a>
</div>
```

---

## Performance Checklist

- [x] CSS Grid for layouts (better than float)
- [x] GPU-accelerated transforms (translateY, scale)
- [x] Efficient event listeners (single DOMContentLoaded)
- [x] Lazy loading ready
- [x] Minimal external dependencies
- [x] Optimized image paths
- [x] Minified production CSS/JS

---

## Browser Support

- ✅ Chrome 88+
- ✅ Firefox 103+
- ✅ Safari 16+
- ✅ Edge (latest)
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

*Glass morphism requires modern browser support for `backdrop-filter` CSS property*

---

## Development Tools

### Local Testing
```powershell
python manage.py runserver
# http://localhost:8000/
```

### Django Shell
```powershell
python manage.py shell
from core.models import Clergy, Event, Sermon
```

### Create Superuser
```powershell
python manage.py createsuperuser
# Then visit http://localhost:8000/admin/
```

### Static Files
```powershell
python manage.py collectstatic
```

---

*Design System v1.0 - August 2026*
*Premium Anglican Church Website*
