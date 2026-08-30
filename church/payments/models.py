from django.db import models
from django.utils import timezone
from core.models import FamilyMember


class PaymentMethod(models.Model):
    """Payment Methods (Till Numbers, Bank Accounts, etc.)"""
    METHOD_TYPE_CHOICES = [
        ('mpesa', 'M-Pesa'),
        ('bank_transfer', 'Bank Transfer'),
    ]

    name = models.CharField(max_length=200)
    method_type = models.CharField(max_length=50, choices=METHOD_TYPE_CHOICES)
    till_number = models.CharField(max_length=50, blank=True, unique=True)  # For M-Pesa
    account_number = models.CharField(max_length=50, blank=True)
    account_name = models.CharField(max_length=200, blank=True)
    bank_name = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.get_method_type_display()})"


class DonationType(models.Model):
    """Types of Donations/Contributions"""
    TYPE_CHOICES = [
        ('tithe', 'Tithe'),
        ('offering', 'Offering'),
        ('special_offering', 'Special Offering'),
        ('donation', 'General Donation'),
        ('building_fund', 'Building Fund'),
        ('welfare', 'Welfare'),
        ('outreach', 'Outreach'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=200, choices=TYPE_CHOICES)
    description = models.TextField(blank=True)
    percentage_allocation = models.DecimalField(max_digits=5, decimal_places=2, default=0, help_text="Percentage for specific allocation")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.get_name_display()


class Donation(models.Model):
    """Donation/Contribution Record"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded'),
    ]

    donation_type = models.ForeignKey(DonationType, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=3, default='KES')
    donor_name = models.CharField(max_length=200)
    donor_phone = models.CharField(max_length=20, blank=True)
    donor_family = models.ForeignKey(FamilyMember, on_delete=models.SET_NULL, null=True, blank=True, related_name='donations')
    payment_method = models.ForeignKey(PaymentMethod, on_delete=models.SET_NULL, null=True)
    payment_reference = models.CharField(max_length=100, blank=True, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    anonymous = models.BooleanField(default=False)
    receipt_number = models.CharField(max_length=50, blank=True, unique=True)
    notes = models.TextField(blank=True)
    transaction_date = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-transaction_date']

    def __str__(self):
        return f"{self.donor_name} - {self.amount} {self.currency} ({self.donation_type})"

    def save(self, *args, **kwargs):
        if not self.receipt_number:
            import random
            import string
            self.receipt_number = f"REC-{int(timezone.now().timestamp())}-{random.randint(1000, 9999)}"
        super().save(*args, **kwargs)


class MpesaTransaction(models.Model):
    """M-Pesa Transaction Records"""
    STATUS_CHOICES = [
        ('success', 'Success'),
        ('failed', 'Failed'),
        ('pending', 'Pending'),
    ]

    merchant_request_id = models.CharField(max_length=255, unique=True)
    checkout_request_id = models.CharField(max_length=255, unique=True)
    response_code = models.CharField(max_length=10, blank=True)
    response_description = models.TextField(blank=True)
    customer_message = models.TextField(blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    phone_number = models.CharField(max_length=20)
    till_number = models.CharField(max_length=50)
    donation = models.OneToOneField(Donation, on_delete=models.CASCADE, null=True, blank=True, related_name='mpesa_transaction')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    mpesa_receipt_code = models.CharField(max_length=50, blank=True)
    transaction_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"M-Pesa: {self.phone_number} - {self.amount} KES"


class DonationReport(models.Model):
    """Donation Summary Reports"""
    PERIOD_CHOICES = [
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('yearly', 'Yearly'),
    ]

    period = models.CharField(max_length=20, choices=PERIOD_CHOICES)
    start_date = models.DateField()
    end_date = models.DateField()
    donation_type = models.ForeignKey(DonationType, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=15, decimal_places=2)
    number_of_donations = models.IntegerField()
    average_donation = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-start_date']
        unique_together = ['period', 'donation_type', 'start_date']

    def __str__(self):
        return f"{self.get_period_display()} {self.start_date} - {self.donation_type}"
