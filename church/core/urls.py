from django.urls import path, include
from rest_framework.routers import DefaultRouter
from core.views import (
    ParishInfoViewSet, ClergyViewSet, SermonViewSet, EventViewSet,
    FamilyMemberViewSet, FamilyViewSet, AnnouncementViewSet, ContactViewSet,
    announcement_detail
)

router = DefaultRouter()
router.register(r'parish', ParishInfoViewSet, basename='parish')
router.register(r'clergy', ClergyViewSet, basename='clergy')
router.register(r'sermons', SermonViewSet, basename='sermon')
router.register(r'events', EventViewSet, basename='event')
router.register(r'family-members', FamilyMemberViewSet, basename='family-member')
router.register(r'families', FamilyViewSet, basename='family')
router.register(r'announcements', AnnouncementViewSet, basename='announcement')
router.register(r'contacts', ContactViewSet, basename='contact')

urlpatterns = [
    path('announcements/<int:pk>/', announcement_detail, name='announcement'),
    path('', include(router.urls)),
]
