from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from core.models import ParishInfo, Clergy, Sermon, Event, FamilyMember, Family, Announcement
from payments.models import PaymentMethod, DonationType


class Command(BaseCommand):
    help = 'Populate the database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create Parish Info
        ParishInfo.objects.get_or_create(
            defaults={
                'name': 'ACK St. Agnes Zebra Parish',
                'description': 'A vibrant Anglican Church community dedicated to spreading the Gospel and serving our community with love and compassion.',
                'email': 'info@stakagneszebra.org',
                'phone': '+254 712 345 678',
                'address': 'Zebra, Nairobi, Kenya',
                'website': 'www.stakagneszebra.org',
            }
        )
        self.stdout.write(self.style.SUCCESS('Parish information created'))

        # Create Clergy
        clergy_data = [
            {'name': 'Bishop John Kipchoge', 'position': 'bishop', 'bio': 'Bishop overseeing the diocese with dedication to spiritual growth'},
            {'name': 'Rev. Peter Mutua', 'position': 'vicar', 'bio': 'Vicar in charge of youth ministry and community outreach'},
            {'name': 'Mary Wanjiku', 'position': 'peoples_warden', 'bio': "People's Warden serving the congregation with commitment"},
            {'name': 'David Kariuki', 'position': 'vicars_warden', 'bio': "Vicar's Warden supporting church administration and services"},
            {'name': 'Grace Mwangi', 'position': 'laity', 'bio': 'Active lay member contributing to church activities'},
            {'name': 'Sarah Kiprop', 'position': 'laity', 'bio': 'Dedicated lay member involved in fellowship programs'},
            {'name': 'James Maina', 'position': 'laity', 'bio': 'Lay member supporting community outreach initiatives'},
            {'name': 'Ann Wairimu', 'position': 'laity', 'bio': 'Active lay member in church committees'},
            {'name': 'Paul Ndungu', 'position': 'sunday_school_teacher', 'bio': 'Sunday School teacher nurturing young minds in faith'},
            {'name': 'Ruth Chebet', 'position': 'sunday_school_teacher', 'bio': 'Dedicated Sunday School teacher for children'},
            {'name': 'Michael Kipruto', 'position': 'treasurer', 'bio': 'Church treasurer managing financial affairs with integrity'},
            {'name': 'Lucy Kimani', 'position': 'assistant_treasurer', 'bio': 'Assistant treasurer supporting financial management'},
            {'name': 'Elizabeth Njoroge', 'position': 'secretary', 'bio': 'Church secretary handling administrative duties'},
            {'name': 'John Kamau', 'position': 'choir_member', 'bio': 'Choir member leading worship through music'},
            {'name': 'Rebecca Kiprop', 'position': 'choir_member', 'bio': 'Passionate choir member enhancing services with song'},
            {'name': 'Deacon Samuel Kariuki', 'position': 'deacon', 'bio': 'Deacon supporting community outreach and service'},
        ]
        for i, data in enumerate(clergy_data):
            Clergy.objects.get_or_create(
                name=data['name'],
                defaults={**data, 'order': i, 'is_active': True}
            )
        self.stdout.write(self.style.SUCCESS('Clergy members created'))

        # Create Sermons
        sermons_data = [
            {'title': 'Faith in Action', 'bible_reference': 'James 2:24-26', 'preacher_id': 1, 'description': 'A powerful sermon about putting faith into practice...'},
            {'title': 'Love Thy Neighbor', 'bible_reference': 'Matthew 22:39', 'preacher_id': 2, 'description': 'Understanding the greatest commandment...'},
            {'title': 'Forgiveness and Grace', 'bible_reference': 'Ephesians 4:32', 'preacher_id': 1, 'description': 'The power of forgiveness in our lives...'},
        ]
        for data in sermons_data:
            Sermon.objects.get_or_create(
                title=data['title'],
                defaults={
                    'description': data['description'],
                    'bible_reference': data['bible_reference'],
                    'preacher_id': data['preacher_id'],
                    'date_preached': timezone.now(),
                    'featured': True,
                }
            )
        self.stdout.write(self.style.SUCCESS('Sermons created'))

        # Create Announcements
        announcements_data = [
            {'title': 'Sunday Service', 'content': 'Join us every Sunday at 8:00 AM and 10:30 AM for Holy Communion'},
            {'title': 'Midweek Prayer Meeting', 'content': 'Every Wednesday at 7:00 PM in the Parish Hall'},
            {'title': 'Youth Fellowship', 'content': 'Every Friday at 6:00 PM. All youth welcome!'},
        ]
        for i, data in enumerate(announcements_data):
            Announcement.objects.get_or_create(
                title=data['title'],
                defaults={**data, 'is_active': True, 'priority': i}
            )
        self.stdout.write(self.style.SUCCESS('Announcements created'))

        # Create Events
        events_data = [
            {
                'title': 'Youth Fellowship Retreat',
                'event_type': 'retreat',
                'description': 'A weekend of fellowship, worship, and spiritual growth for our youth',
                'date': timezone.now() + timedelta(days=7),
                'location': 'Parish Hall',
            },
            {
                'title': 'Annual Harvest Festival',
                'event_type': 'conference',
                'description': 'Celebrating Gods provision with food, games, music, and fellowship',
                'date': timezone.now() + timedelta(days=14),
                'location': 'Church Grounds',
            },
            {
                'title': 'Midweek Bible Study',
                'event_type': 'bible_study',
                'description': 'Weekly Bible study and discussion group',
                'date': timezone.now() + timedelta(days=3),
                'location': 'Parish Hall',
            },
        ]
        for i, data in enumerate(events_data):
            Event.objects.get_or_create(
                title=data['title'],
                defaults={**data, 'featured': i == 0, 'registration_open': True}
            )
        self.stdout.write(self.style.SUCCESS('Events created'))

        # Create Family Members
        members_data = [
            {'first_name': 'John', 'last_name': 'Kipchoge', 'email': 'john@example.com', 'occupation': 'Teacher'},
            {'first_name': 'Mary', 'last_name': 'Kipchoge', 'email': 'mary@example.com', 'occupation': 'Nurse'},
            {'first_name': 'David', 'last_name': 'Mutua', 'email': 'david@example.com', 'occupation': 'Engineer'},
        ]
        for data in members_data:
            FamilyMember.objects.get_or_create(
                first_name=data['first_name'],
                last_name=data['last_name'],
                defaults={**data, 'is_active': True}
            )
        self.stdout.write(self.style.SUCCESS('Family members created'))

        # Create Family Units
        try:
            head = FamilyMember.objects.get(first_name='John', last_name='Kipchoge')
            family, created = Family.objects.get_or_create(
                name='Kipchoge Family',
                defaults={'head_of_family': head, 'address': 'Zebra, Nairobi', 'is_active': True}
            )
            if created:
                family.members.add(*FamilyMember.objects.filter(last_name='Kipchoge'))
            self.stdout.write(self.style.SUCCESS('Families created'))
        except:
            pass

        # Create Donation Types
        donation_types = [
            {'name': 'tithe', 'description': '10% of your income'},
            {'name': 'offering', 'description': 'Voluntary offering during service'},
            {'name': 'special_offering', 'description': 'Special offering for church projects'},
            {'name': 'donation', 'description': 'General donation'},
            {'name': 'building_fund', 'description': 'Support building and renovation projects'},
            {'name': 'welfare', 'description': 'Help members in need'},
            {'name': 'outreach', 'description': 'Community outreach programs'},
        ]
        for data in donation_types:
            DonationType.objects.get_or_create(
                name=data['name'],
                defaults={**data, 'is_active': True}
            )
        self.stdout.write(self.style.SUCCESS('Donation types created'))

        # Create Payment Methods
        payment_methods = [
            {'name': 'Tithes & Offerings', 'method_type': 'mpesa', 'till_number': '174379'},
            {'name': 'Building Fund', 'method_type': 'mpesa', 'till_number': '374379'},
            {'name': 'Welfare Fund', 'method_type': 'mpesa', 'till_number': '474379'},
            {'name': 'Bank Transfer', 'method_type': 'bank_transfer', 'account_name': 'ACK Zebra Parish'},
        ]
        for data in payment_methods:
            PaymentMethod.objects.get_or_create(
                name=data['name'],
                defaults={**data, 'is_active': True}
            )
        self.stdout.write(self.style.SUCCESS('Payment methods created'))

        self.stdout.write(self.style.SUCCESS('\nAll sample data created successfully!'))
        self.stdout.write('\nNext steps:')
        self.stdout.write('1. Login to admin panel: http://localhost:8000/admin')
        self.stdout.write('2. Review and edit the sample data')
        self.stdout.write('3. Add more clergy, events, and sermons as needed')
        self.stdout.write('4. Configure M-Pesa credentials for payments')