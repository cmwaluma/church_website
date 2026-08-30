from rest_framework import serializers
from core.models import (
    ParishInfo, Clergy, Sermon, Event, FamilyMember, Family, Announcement, Contact
)


class ParishInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParishInfo
        fields = '__all__'


class ClergySerializer(serializers.ModelSerializer):
    position_display = serializers.CharField(source='get_position_display', read_only=True)

    class Meta:
        model = Clergy
        fields = ['id', 'name', 'position', 'position_display', 'bio', 'email', 'phone', 'image', 'order', 'is_active', 'created_at', 'updated_at']


class SermonSerializer(serializers.ModelSerializer):
    preacher_name = serializers.CharField(source='preacher.name', read_only=True)

    class Meta:
        model = Sermon
        fields = ['id', 'title', 'description', 'preacher', 'preacher_name', 'bible_reference', 'date_preached', 'audio_file', 'video_url', 'thumbnail', 'featured', 'views', 'created_at', 'updated_at']


class EventSerializer(serializers.ModelSerializer):
    event_type_display = serializers.CharField(source='get_event_type_display', read_only=True)

    class Meta:
        model = Event
        fields = ['id', 'title', 'description', 'event_type', 'event_type_display', 'date', 'location', 'image', 'organizer', 'max_attendees', 'registration_open', 'featured', 'created_at', 'updated_at']


class FamilyMemberSerializer(serializers.ModelSerializer):
    gender_display = serializers.CharField(source='get_gender_display', read_only=True)

    class Meta:
        model = FamilyMember
        fields = ['id', 'first_name', 'last_name', 'email', 'phone', 'date_of_birth', 'gender', 'gender_display', 'address', 'occupation', 'photo', 'member_id', 'is_active', 'join_date', 'updated_at']


class FamilySerializer(serializers.ModelSerializer):
    members = FamilyMemberSerializer(many=True, read_only=True)
    head_of_family_name = serializers.CharField(source='head_of_family.first_name', read_only=True)

    class Meta:
        model = Family
        fields = ['id', 'name', 'head_of_family', 'head_of_family_name', 'members', 'address', 'phone', 'email', 'is_active', 'created_at', 'updated_at']


class AnnouncementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Announcement
        fields = ['id', 'title', 'content', 'image', 'priority', 'is_active', 'created_at', 'updated_at', 'expiry_date']


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ['id', 'name', 'email', 'phone', 'subject', 'message', 'is_read', 'created_at']
