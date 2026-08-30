"""
Management command to initialize payment methods for the church
Specifically sets up M-Pesa with paybill 400222 and account 34278
"""

from django.core.management.base import BaseCommand
from django.conf import settings
from payments.models import PaymentMethod, DonationType


class Command(BaseCommand):
    help = 'Initialize payment methods and donation types for the church'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('🔧 Initializing Payment Methods...'))

        # Get M-Pesa config
        payment_config = settings.PAYMENT_CONFIG
        paybill_number = payment_config.get('MPESA_PAYBILL_NUMBER', '400222')
        account_number = payment_config.get('MPESA_ACCOUNT_NUMBER', '34278')

        # Delete existing M-Pesa payment methods to avoid duplicates
        mpesa_count = PaymentMethod.objects.filter(method_type='mpesa').delete()
        if mpesa_count[0] > 0:
            self.stdout.write(self.style.WARNING(f'⚠️  Removed {mpesa_count[0]} existing M-Pesa payment methods'))

        # Create new M-Pesa Payment Method
        mpesa_method = PaymentMethod.objects.create(
            method_type='mpesa',
            name='M-Pesa Paybill',
            till_number=paybill_number,
            account_number=account_number,
            account_name='ACK St. Agnes Zebra Parish',
            description=f'Pay via M-Pesa to paybill {paybill_number} and account number {account_number}',
            is_active=True,
        )

        self.stdout.write(
            self.style.SUCCESS(f'✅ Created M-Pesa Payment Method:')
        )
        self.stdout.write(f'   Paybill: {paybill_number}')
        self.stdout.write(f'   Account: {account_number}')

        # Initialize Donation Types (clean up duplicates first)
        DonationType.objects.all().delete()
        self.stdout.write(self.style.WARNING('⚠️  Cleared existing donation types'))

        donation_types_data = [
            {
                'name': 'tithe',
                'description': 'Tithe - 10% of earnings given to the church',
                'percentage_allocation': 50,
            },
            {
                'name': 'offering',
                'description': 'General offering for church operations',
                'percentage_allocation': 20,
            },
            {
                'name': 'special_offering',
                'description': 'Special offering for specific church projects',
                'percentage_allocation': 15,
            },
            {
                'name': 'donation',
                'description': 'General donation to support the church mission',
                'percentage_allocation': 5,
            },
            {
                'name': 'building_fund',
                'description': 'Contribution to church building projects',
                'percentage_allocation': 5,
            },
            {
                'name': 'welfare',
                'description': 'Support for church welfare and community aid',
                'percentage_allocation': 2,
            },
            {
                'name': 'outreach',
                'description': 'Support for church outreach and mission programs',
                'percentage_allocation': 2,
            },
            {
                'name': 'other',
                'description': 'Other donations',
                'percentage_allocation': 1,
            },
        ]

        for dtype_data in donation_types_data:
            dtype = DonationType.objects.create(
                name=dtype_data['name'],
                description=dtype_data['description'],
                percentage_allocation=dtype_data['percentage_allocation'],
                is_active=True,
            )
            self.stdout.write(
                self.style.SUCCESS(f'✅ Created Donation Type: {dtype.get_name_display()}')
            )

        # Ensure Bank Transfer method exists
        bank_method, created = PaymentMethod.objects.get_or_create(
            method_type='bank_transfer',
            defaults={
                'name': 'Bank Transfer',
                'account_name': 'ACK St. Agnes Zebra Parish',
                'description': 'Pay via bank transfer to the church account',
                'is_active': True,
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✅ Created Bank Transfer Payment Method'))

        self.stdout.write(self.style.SUCCESS('\n✨ Payment system initialized successfully!'))
        self.stdout.write(self.style.SUCCESS(f'\n📱 M-Pesa Details:'))
        self.stdout.write(f'   Paybill Number: {paybill_number}')
        self.stdout.write(f'   Account Number: {account_number}')
        self.stdout.write(f'   Church Name: ACK St. Agnes Zebra Parish')
        self.stdout.write(f'\n💡 Remember to set M-Pesa API credentials in settings.py:')
        self.stdout.write(f'   - MPESA_CONSUMER_KEY')
        self.stdout.write(f'   - MPESA_CONSUMER_SECRET')
        self.stdout.write(f'   - CALLBACK_URL (for production deployment)')
