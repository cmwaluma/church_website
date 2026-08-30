from django.contrib import admin
from payments.models import (
    PaymentMethod, DonationType, Donation, MpesaTransaction, DonationReport
)


@admin.register(PaymentMethod)
class PaymentMethodAdmin(admin.ModelAdmin):
    list_display = ['name', 'method_type', 'till_number', 'is_active']
    list_filter = ['method_type', 'is_active']
    search_fields = ['name', 'till_number', 'account_number']
    fieldsets = (
        ('Payment Method', {
            'fields': ('name', 'method_type', 'description')
        }),
        ('M-Pesa Details', {
            'fields': ('till_number',),
            'classes': ('collapse',)
        }),
        ('Bank Details', {
            'fields': ('account_number', 'account_name', 'bank_name'),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
    )


@admin.register(DonationType)
class DonationTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'percentage_allocation', 'is_active']
    list_filter = ['is_active']
    fieldsets = (
        ('Type Information', {
            'fields': ('name', 'description')
        }),
        ('Allocation', {
            'fields': ('percentage_allocation',)
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
    )


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ['donor_name', 'amount', 'donation_type', 'payment_method', 'status', 'transaction_date']
    list_filter = ['donation_type', 'status', 'payment_method', 'transaction_date']
    search_fields = ['donor_name', 'donor_phone', 'receipt_number', 'payment_reference']
    readonly_fields = ['receipt_number', 'transaction_date', 'updated_at']
    fieldsets = (
        ('Donation Information', {
            'fields': ('donation_type', 'amount', 'currency')
        }),
        ('Donor Information', {
            'fields': ('donor_name', 'donor_phone', 'donor_family', 'anonymous')
        }),
        ('Payment Details', {
            'fields': ('payment_method', 'payment_reference', 'receipt_number')
        }),
        ('Status & Notes', {
            'fields': ('status', 'notes', 'transaction_date', 'completed_at', 'updated_at')
        }),
    )


@admin.register(MpesaTransaction)
class MpesaTransactionAdmin(admin.ModelAdmin):
    list_display = ['phone_number', 'amount', 'till_number', 'status', 'transaction_date']
    list_filter = ['status', 'created_at']
    search_fields = ['phone_number', 'mpesa_receipt_code', 'checkout_request_id']
    readonly_fields = ['merchant_request_id', 'checkout_request_id', 'created_at', 'updated_at']
    fieldsets = (
        ('Transaction IDs', {
            'fields': ('merchant_request_id', 'checkout_request_id', 'mpesa_receipt_code')
        }),
        ('Payment Details', {
            'fields': ('phone_number', 'amount', 'till_number', 'donation')
        }),
        ('Response', {
            'fields': ('status', 'response_code', 'response_description', 'customer_message')
        }),
        ('Dates', {
            'fields': ('transaction_date', 'created_at', 'updated_at')
        }),
    )


@admin.register(DonationReport)
class DonationReportAdmin(admin.ModelAdmin):
    list_display = ['period', 'start_date', 'end_date', 'donation_type', 'total_amount', 'number_of_donations']
    list_filter = ['period', 'donation_type', 'start_date']
    search_fields = ['donation_type__name']
    readonly_fields = ['created_at']
    fieldsets = (
        ('Report Period', {
            'fields': ('period', 'start_date', 'end_date')
        }),
        ('Donation Type', {
            'fields': ('donation_type',)
        }),
        ('Statistics', {
            'fields': ('total_amount', 'number_of_donations', 'average_donation')
        }),
        ('Created', {
            'fields': ('created_at',)
        }),
    )

    def has_add_permission(self, request):
        return False
