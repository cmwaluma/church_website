from rest_framework import serializers
from payments.models import PaymentMethod, DonationType, Donation, MpesaTransaction, DonationReport


class PaymentMethodSerializer(serializers.ModelSerializer):
    method_type_display = serializers.CharField(source='get_method_type_display', read_only=True)

    class Meta:
        model = PaymentMethod
        fields = ['id', 'name', 'method_type', 'method_type_display', 'till_number', 'account_number', 'account_name', 'bank_name', 'description', 'is_active', 'created_at', 'updated_at']


class DonationTypeSerializer(serializers.ModelSerializer):
    name_display = serializers.CharField(source='get_name_display', read_only=True)

    class Meta:
        model = DonationType
        fields = ['id', 'name', 'name_display', 'description', 'percentage_allocation', 'is_active', 'created_at', 'updated_at']


class DonationSerializer(serializers.ModelSerializer):
    donation_type_name = serializers.CharField(source='donation_type.get_name_display', read_only=True)
    payment_method_name = serializers.CharField(source='payment_method.name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Donation
        fields = ['id', 'donation_type', 'donation_type_name', 'amount', 'currency', 'donor_name', 'donor_phone', 'donor_family', 'payment_method', 'payment_method_name', 'payment_reference', 'status', 'status_display', 'anonymous', 'receipt_number', 'notes', 'transaction_date', 'completed_at', 'updated_at']


class MpesaTransactionSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = MpesaTransaction
        fields = ['id', 'merchant_request_id', 'checkout_request_id', 'response_code', 'response_description', 'customer_message', 'amount', 'phone_number', 'till_number', 'donation', 'status', 'status_display', 'mpesa_receipt_code', 'transaction_date', 'created_at', 'updated_at']


class DonationReportSerializer(serializers.ModelSerializer):
    period_display = serializers.CharField(source='get_period_display', read_only=True)
    donation_type_name = serializers.CharField(source='donation_type.get_name_display', read_only=True)

    class Meta:
        model = DonationReport
        fields = ['id', 'period', 'period_display', 'start_date', 'end_date', 'donation_type', 'donation_type_name', 'total_amount', 'number_of_donations', 'average_donation', 'created_at']
