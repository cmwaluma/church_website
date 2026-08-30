
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from church.views import ( index, clergy_list, sermon_list, sermon_detail, event_list, event_detail,
    families_list, donation_view, contact_view)

urlpatterns = [
    # Frontend URLs
    path('', index, name='home'),
    path('clergy/', clergy_list, name='clergy'),
    path('sermons/', sermon_list, name='sermons'),
    path('sermon/<int:pk>/', sermon_detail, name='sermon-detail'),
    path('events/', event_list, name='events'),
    path('event/<int:pk>/', event_detail, name='event-detail'),
    path('families/', families_list, name='families'),
    path('donate/', donation_view, name='donation'),
    path('contact/', contact_view, name='contact'),
    
    # Admin and API
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),
    path('api/payments/', include('payments.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
