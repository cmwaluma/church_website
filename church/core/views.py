from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView
from core.models import (
    ParishInfo, Clergy, Sermon, Event, FamilyMember, Family, Announcement, Contact
)
from core.serializers import (
    ParishInfoSerializer, ClergySerializer, SermonSerializer, EventSerializer,
    FamilyMemberSerializer, FamilySerializer, AnnouncementSerializer, ContactSerializer
)


class ParishInfoViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Parish Information"""
    queryset = ParishInfo.objects.all()
    serializer_class = ParishInfoSerializer


class ClergyViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Clergy"""
    queryset = Clergy.objects.filter(is_active=True)
    serializer_class = ClergySerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'position', 'bio']
    ordering_fields = ['order', 'name']
    ordering = ['order']


class SermonViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Sermons"""
    queryset = Sermon.objects.all()
    serializer_class = SermonSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['title', 'description', 'bible_reference']
    ordering_fields = ['date_preached', 'views']
    ordering = ['-date_preached']

    @action(detail=True, methods=['post'])
    def increment_views(self, request, pk=None):
        """Increment sermon views"""
        sermon = self.get_object()
        sermon.views += 1
        sermon.save()
        return Response({'views': sermon.views})

    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured sermons"""
        sermons = self.get_queryset().filter(featured=True)
        serializer = self.get_serializer(sermons, many=True)
        return Response(serializer.data)


class EventViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Events"""
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['title', 'description', 'location', 'event_type']
    ordering_fields = ['date', 'created_at']
    ordering = ['-date']

    @action(detail=False, methods=['get'])
    def upcoming(self, request):
        """Get upcoming events"""
        from django.utils import timezone
        events = self.get_queryset().filter(date__gte=timezone.now())
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured events"""
        events = self.get_queryset().filter(featured=True)
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)


class FamilyMemberViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Family Members"""
    queryset = FamilyMember.objects.filter(is_active=True)
    serializer_class = FamilyMemberSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['first_name', 'last_name', 'email', 'phone']
    ordering_fields = ['last_name', 'join_date']
    ordering = ['last_name']


class FamilyViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Families"""
    queryset = Family.objects.filter(is_active=True)
    serializer_class = FamilySerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'address', 'email', 'phone']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']


class AnnouncementViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Announcements"""
    queryset = Announcement.objects.filter(is_active=True)
    serializer_class = AnnouncementSerializer
    filter_backends = [OrderingFilter]
    ordering_fields = ['priority', 'created_at']
    ordering = ['-priority', '-created_at']


class ContactViewSet(viewsets.ModelViewSet):
    """ViewSet for Contact Messages"""
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

    def create(self, request, *args, **kwargs):
        """Create a new contact message"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'])
    def unread(self, request):
        """Get unread messages"""
        messages = self.get_queryset().filter(is_read=False)
        serializer = self.get_serializer(messages, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        """Mark message as read"""
        contact = self.get_object()
        contact.is_read = True
        contact.save()
        return Response({'status': 'message marked as read'})


# Template Views
def announcement_detail(request, pk):
    """Display announcement detail page"""
    announcement = get_object_or_404(Announcement, pk=pk, is_active=True)
    context = {
        'announcement': announcement,
        'announcements': Announcement.objects.filter(is_active=True)[:3]
    }
    return render(request, 'core/announcement_detail.html', context)
