from django.contrib import admin
from core.models import (
    ParishInfo, Clergy, Sermon, Event, FamilyMember, Family, Announcement, Contact
)


@admin.register(ParishInfo)
class ParishInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'logo')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'address', 'website')
        }),
        ('Location', {
            'fields': ('latitude', 'longitude')
        }),
    )


@admin.register(Clergy)
class ClergyAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'email', 'is_active', 'order']
    list_filter = ['position', 'is_active']
    search_fields = ['name', 'email']
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'position', 'image', 'email', 'phone')
        }),
        ('Bio', {
            'fields': ('bio',)
        }),
        ('Status', {
            'fields': ('is_active', 'order')
        }),
    )


@admin.register(Sermon)
class SermonAdmin(admin.ModelAdmin):
    list_display = ['title', 'preacher', 'date_preached', 'featured', 'views']
    list_filter = ['date_preached', 'featured', 'created_at']
    search_fields = ['title', 'description', 'bible_reference']
    fieldsets = (
        ('Sermon Information', {
            'fields': ('title', 'description', 'bible_reference')
        }),
        ('Preacher', {
            'fields': ('preacher',)
        }),
        ('Media', {
            'fields': ('thumbnail', 'audio_file', 'video_url')
        }),
        ('Settings', {
            'fields': ('featured', 'date_preached')
        }),
    )
    readonly_fields = ['views']


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'date', 'location', 'featured']
    list_filter = ['date', 'event_type', 'featured']
    search_fields = ['title', 'description', 'location']
    fieldsets = (
        ('Event Information', {
            'fields': ('title', 'description', 'event_type')
        }),
        ('Date & Location', {
            'fields': ('date', 'location')
        }),
        ('Details', {
            'fields': ('image', 'organizer', 'max_attendees')
        }),
        ('Settings', {
            'fields': ('registration_open', 'featured')
        }),
    )


@admin.register(FamilyMember)
class FamilyMemberAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'member_id', 'is_active', 'join_date']
    list_filter = ['is_active', 'gender', 'join_date']
    search_fields = ['first_name', 'last_name', 'email', 'member_id']
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'gender', 'date_of_birth', 'photo')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'address')
        }),
        ('Member Details', {
            'fields': ('member_id', 'occupation', 'join_date')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
    )
    readonly_fields = ['member_id', 'join_date']


@admin.register(Family)
class FamilyAdmin(admin.ModelAdmin):
    list_display = ['name', 'head_of_family', 'email', 'is_active']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'email', 'phone', 'address']
    fieldsets = (
        ('Family Information', {
            'fields': ('name', 'head_of_family', 'members')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'address')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
    )


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'is_active', 'created_at', 'expiry_date']
    list_filter = ['is_active', 'priority', 'created_at']
    search_fields = ['title', 'content']
    fieldsets = (
        ('Announcement', {
            'fields': ('title', 'content', 'image')
        }),
        ('Settings', {
            'fields': ('priority', 'is_active', 'expiry_date')
        }),
    )


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['name', 'email', 'subject', 'message', 'created_at']
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Message', {
            'fields': ('subject', 'message')
        }),
        ('Status', {
            'fields': ('is_read', 'created_at')
        }),
    )

    def has_add_permission(self, request):
        return False
