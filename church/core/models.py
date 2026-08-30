from django.db import models
from django.core.validators import URLValidator
from django.utils import timezone


class ParishInfo(models.Model):
    """Parish/Church information"""
    name = models.CharField(max_length=200, default='ACK St. Agnes Zebra Parish')
    description = models.TextField(blank=True)
    address = models.CharField(max_length=300, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    website = models.URLField(blank=True)
    logo = models.ImageField(upload_to='parish/', blank=True, null=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Parish Information"

    def __str__(self):
        return self.name


class Clergy(models.Model):
    """Church Clergy/Leadership"""
    POSITION_CHOICES = [
        ('bishop', 'Bishop'),
        ('vicar', 'Vicar'),
        ('peoples_warden', "People's Warden"),
        ('vicars_warden', "Vicar's Warden"),
        ('laity', 'Laity'),
        ('sunday_school_teacher', 'Sunday School Teacher'),
        ('treasurer', 'Treasurer'),
        ('assistant_treasurer', 'Assistant Treasurer'),
        ('secretary', 'Secretary'),
        ('choir_member', 'Choir Member'),
        ('priest', 'Priest'),
        ('deacon', 'Deacon'),
        ('reader', 'Reader'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=200)
    position = models.CharField(max_length=50, choices=POSITION_CHOICES)
    bio = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    image = models.ImageField(upload_to='clergy/', blank=True, null=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Clergy"
        ordering = ['order', 'name']

    def __str__(self):
        return f"{self.name} - {self.get_position_display()}"


class Sermon(models.Model):
    """Church Sermons"""
    title = models.CharField(max_length=300)
    description = models.TextField()
    preacher = models.ForeignKey(Clergy, on_delete=models.SET_NULL, null=True, blank=True)
    bible_reference = models.CharField(max_length=200, blank=True)
    date_preached = models.DateField()
    audio_file = models.FileField(upload_to='sermons/audio/', blank=True, null=True)
    video_url = models.URLField(blank=True)
    thumbnail = models.ImageField(upload_to='sermons/thumbnails/', blank=True, null=True)
    featured = models.BooleanField(default=False)
    views = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date_preached']

    def __str__(self):
        return self.title


class Event(models.Model):
    """Parish Events and Activities"""
    EVENT_TYPE_CHOICES = [
        ('service', 'Service'),
        ('prayer_meeting', 'Prayer Meeting'),
        ('bible_study', 'Bible Study'),
        ('youth_event', 'Youth Event'),
        ('women_event', 'Women Event'),
        ('men_event', 'Men Event'),
        ('conference', 'Conference'),
        ('retreat', 'Retreat'),
        ('fellowship', 'Fellowship'),
        ('outreach', 'Outreach'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=300)
    description = models.TextField()
    event_type = models.CharField(max_length=50, choices=EVENT_TYPE_CHOICES)
    date = models.DateTimeField()
    location = models.CharField(max_length=300)
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    organizer = models.CharField(max_length=200, blank=True)
    max_attendees = models.IntegerField(null=True, blank=True)
    registration_open = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return self.title


class FamilyMember(models.Model):
    """Family/Church Member Information"""
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    date_of_birth = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    address = models.TextField(blank=True)
    occupation = models.CharField(max_length=200, blank=True)
    photo = models.ImageField(upload_to='members/', blank=True, null=True)
    member_id = models.CharField(max_length=50, unique=True, blank=True)
    is_active = models.BooleanField(default=True)
    join_date = models.DateField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def save(self, *args, **kwargs):
        if not self.member_id:
            from django.utils.text import slugify
            base_id = slugify(f"{self.first_name}-{self.last_name}")
            self.member_id = f"MEM-{base_id}-{int(timezone.now().timestamp())}"
        super().save(*args, **kwargs)


class Family(models.Model):
    """Family/Household Unit"""
    name = models.CharField(max_length=200)
    head_of_family = models.ForeignKey(FamilyMember, on_delete=models.CASCADE, related_name='family_head')
    members = models.ManyToManyField(FamilyMember, related_name='families')
    address = models.TextField()
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Families"
        ordering = ['name']

    def __str__(self):
        return self.name


class Announcement(models.Model):
    """Parish Announcements"""
    title = models.CharField(max_length=300)
    content = models.TextField()
    image = models.ImageField(upload_to='announcements/', blank=True, null=True)
    priority = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expiry_date = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-priority', '-created_at']

    def __str__(self):
        return self.title


class Contact(models.Model):
    """Contact Us Messages"""
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"
