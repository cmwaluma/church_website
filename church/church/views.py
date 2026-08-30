from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_http_methods
from django.core.mail import send_mail
from django.conf import settings
from core.models import Clergy, Sermon, Event, FamilyMember, Family, Announcement, Contact
from payments.models import PaymentMethod, DonationType


def index(request):
    """Home page view"""
    announcements = Announcement.objects.filter(is_active=True)[:4]
    from django.utils import timezone
    upcoming_events = Event.objects.filter(date__gte=timezone.now())[:3]
    sermons = Sermon.objects.all()[:6]
    
    context = {
        'announcements': announcements,
        'upcoming_events': upcoming_events,
        'sermons': sermons,
    }
    return render(request, 'core/index.html', context)


def clergy_list(request):
    """List all clergy"""
    clergy_members = Clergy.objects.filter(is_active=True).order_by('order')

    # Group clergy by position for display
    clergy_by_position = {}
    for clergy in clergy_members:
        position_display = clergy.get_position_display()
        if position_display not in clergy_by_position:
            clergy_by_position[position_display] = []
        clergy_by_position[position_display].append(clergy)

    context = {
        'clergy_members': clergy_members,
        'clergy_by_position': clergy_by_position,
    }
    return render(request, 'core/clergy.html', context)


def sermon_list(request):
    """List all sermons"""
    sermons = Sermon.objects.all()
    
    context = {
        'sermons': sermons,
    }
    return render(request, 'core/sermons.html', context)


def sermon_detail(request, pk):
    """Sermon detail view"""
    sermon = get_object_or_404(Sermon, pk=pk)
    sermon.views += 1
    sermon.save()
    
    context = {
        'sermon': sermon,
    }
    return render(request, 'core/sermon_detail.html', context)


def event_list(request):
    """List all events"""
    from django.utils import timezone
    events = Event.objects.filter(date__gte=timezone.now()).order_by('date')
    
    # Filter by type if requested
    event_type = request.GET.get('type')
    if event_type:
        events = events.filter(event_type=event_type)
    
    context = {
        'events': events,
    }
    return render(request, 'core/events.html', context)


def event_detail(request, pk):
    """Event detail view"""
    event = get_object_or_404(Event, pk=pk)
    
    context = {
        'event': event,
    }
    return render(request, 'core/event_detail.html', context)


def families_list(request):
    """List all families"""
    families = Family.objects.filter(is_active=True)
    
    context = {
        'families': families,
    }
    return render(request, 'core/families.html', context)


def donation_view(request):
    """Donation form view"""
    payment_methods = PaymentMethod.objects.filter(is_active=True)
    donation_types = DonationType.objects.filter(is_active=True)
    
    context = {
        'payment_methods': payment_methods,
        'donation_types': donation_types,
    }
    return render(request, 'payments/donation.html', context)


@require_http_methods(["GET", "POST"])
def contact_view(request):
    """Contact form view"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone', '')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        if name and email and subject and message:
            # Save contact to database
            Contact.objects.create(
                name=name,
                email=email,
                phone=phone,
                subject=subject,
                message=message
            )
            
            # Send email to the church
            try:
                email_body = f"""
New Contact Message from {name}

From: {email}
Phone: {phone if phone else 'Not provided'}
Subject: {subject}

Message:
{message}

---
This message was sent through the church website contact form.
                """
                
                # Send email to church admin
                send_mail(
                    subject=f"Church Website Contact: {subject}",
                    message=email_body,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=['cmwaluma1@gmail.com'],  # Change to your church email
                    fail_silently=False,
                )
                
                # Send confirmation email to the sender
                confirmation_body = f"""
Dear {name},

Thank you for contacting ACK St. Agnes Zebra Parish. We have received your message and will get back to you as soon as possible.

Your message:
Subject: {subject}
Message: {message}

Best regards,
ACK St. Agnes Zebra Parish
info@stakagneszebra.org
+254 712 345 678
                """
                
                send_mail(
                    subject="We received your message",
                    message=confirmation_body,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[email],
                    fail_silently=False,
                )
            except Exception as e:
                print(f"Error sending email: {e}")
            
            context = {
                'sent': True,
            }
            return render(request, 'core/contact.html', context)
    
    return render(request, 'core/contact.html', {})
