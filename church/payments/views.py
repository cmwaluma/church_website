from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.utils import timezone
import requests
import json
from datetime import datetime
from payments.models import (
    PaymentMethod, DonationType, Donation, MpesaTransaction, DonationReport
)
from payments.serializers import (
    PaymentMethodSerializer, DonationTypeSerializer, DonationSerializer,
    MpesaTransactionSerializer, DonationReportSerializer
)


class PaymentMethodViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Payment Methods"""
    queryset = PaymentMethod.objects.filter(is_active=True)
    serializer_class = PaymentMethodSerializer


class DonationTypeViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Donation Types"""
    queryset = DonationType.objects.filter(is_active=True)
    serializer_class = DonationTypeSerializer


class DonationViewSet(viewsets.ModelViewSet):
    """ViewSet for Donations"""
    queryset = Donation.objects.all()
    serializer_class = DonationSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        """Create a new donation"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'])
    def recent_donations(self, request):
        """Get recent donations"""
        donations = self.get_queryset().filter(status='completed').order_by('-transaction_date')[:10]
        serializer = self.get_serializer(donations, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Get donation statistics"""
        from django.db.models import Sum, Count, Avg
        stats = Donation.objects.filter(status='completed').aggregate(
            total_amount=Sum('amount'),
            total_count=Count('id'),
            average_donation=Avg('amount')
        )
        return Response(stats or {'total_amount': 0, 'total_count': 0, 'average_donation': 0})

    @action(detail=False, methods=['get'])
    def by_type(self, request):
        """Get donations by type"""
        from django.db.models import Sum
        donation_type = request.query_params.get('type')
        if donation_type:
            donations = self.get_queryset().filter(donation_type__name=donation_type, status='completed')
        else:
            donations = self.get_queryset().filter(status='completed')
        
        summary = {}
        for dtype in DonationType.objects.filter(is_active=True):
            amount = donations.filter(donation_type=dtype).aggregate(Sum('amount'))['amount__sum'] or 0
            count = donations.filter(donation_type=dtype).count()
            summary[dtype.get_name_display()] = {'amount': amount, 'count': count}
        
        return Response(summary)


class MpesaTransactionViewSet(viewsets.ModelViewSet):
    """ViewSet for M-Pesa Transactions"""
    queryset = MpesaTransaction.objects.all()
    serializer_class = MpesaTransactionSerializer
    permission_classes = [AllowAny]

    @action(detail=False, methods=['post'])
    def initiate_payment(self, request):
        """
        Initiate M-Pesa STK push payment
        Expected data: {
            'amount': 100,
            'phone_number': '254712345678',
            'till_number': '174379',
            'donation_type': 'tithe',
            'donor_name': 'John Doe'
        }
        """
        from django.conf import settings
        
        try:
            amount = request.data.get('amount')
            phone_number = request.data.get('phone_number')
            till_number = request.data.get('till_number')
            donation_type_name = request.data.get('donation_type')
            donor_name = request.data.get('donor_name')

            # Validate input
            if not all([amount, phone_number, till_number, donation_type_name]):
                return Response({'error': 'Missing required fields'}, status=status.HTTP_400_BAD_REQUEST)

            # Get donation type
            try:
                donation_type = DonationType.objects.get(name=donation_type_name)
            except DonationType.DoesNotExist:
                return Response({'error': 'Invalid donation type'}, status=status.HTTP_400_BAD_REQUEST)

            # Get payment method
            try:
                payment_method = PaymentMethod.objects.get(till_number=till_number)
            except PaymentMethod.DoesNotExist:
                return Response({'error': 'Invalid till number'}, status=status.HTTP_400_BAD_REQUEST)

            # Create donation record
            donation = Donation.objects.create(
                donation_type=donation_type,
                amount=amount,
                currency='KES',
                donor_name=donor_name,
                donor_phone=phone_number,
                payment_method=payment_method,
                status='pending'
            )

            # Call M-Pesa API (sandbox for demo)
            access_token = self.get_mpesa_access_token()
            if not access_token:
                donation.status = 'failed'
                donation.save()
                return Response({'error': 'Failed to get M-Pesa token'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

            # STK Push Request
            api_url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
            
            timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
            password = self.generate_mpesa_password(
                settings.PAYMENT_CONFIG['MPESA_BUSINESS_SHORTCODE'],
                settings.PAYMENT_CONFIG['MPESA_PASSKEY'],
                timestamp
            )

            payload = {
                "BusinessShortCode": till_number,
                "Password": password,
                "Timestamp": timestamp,
                "TransactionType": "CustomerPayBillOnline",
                "Amount": int(amount),
                "PartyA": phone_number,
                "PartyB": till_number,
                "PhoneNumber": phone_number,
                "CallBackURL": settings.PAYMENT_CONFIG['CALLBACK_URL'],
                "AccountReference": f"Donation-{donation.id}",
                "TransactionDesc": f"{donation_type.get_name_display()} - {donor_name}"
            }

            headers = {
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
            }

            response = requests.post(api_url, json=payload, headers=headers)
            response_data = response.json()

            # Create M-Pesa transaction record
            if response.status_code == 200 and 'CheckoutRequestID' in response_data:
                mpesa_txn = MpesaTransaction.objects.create(
                    merchant_request_id=response_data.get('MerchantRequestID', ''),
                    checkout_request_id=response_data.get('CheckoutRequestID', ''),
                    response_code=response_data.get('ResponseCode', ''),
                    response_description=response_data.get('ResponseDescription', ''),
                    customer_message=response_data.get('CustomerMessage', ''),
                    amount=amount,
                    phone_number=phone_number,
                    till_number=till_number,
                    donation=donation,
                    status='pending'
                )
                donation.status = 'pending'
                donation.payment_reference = response_data.get('CheckoutRequestID', '')
                donation.save()

                return Response({
                    'success': True,
                    'message': 'STK push sent successfully',
                    'checkout_request_id': response_data.get('CheckoutRequestID'),
                    'donation_id': donation.id,
                    'mpesa_message': response_data.get('CustomerMessage', '')
                }, status=status.HTTP_200_OK)
            else:
                donation.status = 'failed'
                donation.save()
                return Response({
                    'success': False,
                    'error': response_data.get('errorMessage', 'Payment initiation failed')
                }, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    @action(detail=False, methods=['post'])
    def mpesa_callback(self, request):
        """
        M-Pesa callback endpoint
        This receives the payment status from M-Pesa
        """
        try:
            data = request.data
            
            # Parse callback data
            stk_callback = data.get('Body', {}).get('stkCallback', {})
            checkout_request_id = stk_callback.get('CheckoutRequestID')
            result_code = stk_callback.get('ResultCode')
            result_desc = stk_callback.get('ResultDesc')
            callback_metadata = stk_callback.get('CallbackMetadata', {})

            # Find M-Pesa transaction
            try:
                mpesa_txn = MpesaTransaction.objects.get(checkout_request_id=checkout_request_id)
            except MpesaTransaction.DoesNotExist:
                return Response({'error': 'Transaction not found'}, status=status.HTTP_400_BAD_REQUEST)

            if result_code == 0:
                # Payment successful
                mpesa_txn.status = 'success'
                mpesa_txn.response_code = '0'
                mpesa_txn.response_description = 'Transaction successful'
                
                # Extract metadata
                items = callback_metadata.get('Item', [])
                for item in items:
                    if item.get('Name') == 'MpesaReceiptNumber':
                        mpesa_txn.mpesa_receipt_code = item.get('Value')
                    if item.get('Name') == 'TransactionDate':
                        mpesa_txn.transaction_date = datetime.fromtimestamp(item.get('Value') / 1000)

                mpesa_txn.save()

                # Update donation
                if mpesa_txn.donation:
                    mpesa_txn.donation.status = 'completed'
                    mpesa_txn.donation.completed_at = timezone.now()
                    mpesa_txn.donation.save()

                return Response({'success': True, 'message': 'Payment processed successfully'}, status=status.HTTP_200_OK)
            else:
                # Payment failed
                mpesa_txn.status = 'failed'
                mpesa_txn.response_code = str(result_code)
                mpesa_txn.response_description = result_desc
                mpesa_txn.save()

                if mpesa_txn.donation:
                    mpesa_txn.donation.status = 'failed'
                    mpesa_txn.donation.save()

                return Response({'success': False, 'message': result_desc}, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def get_mpesa_access_token(self):
        """Get M-Pesa access token"""
        from django.conf import settings
        import base64

        auth_url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
        
        consumer_key = settings.PAYMENT_CONFIG['MPESA_CONSUMER_KEY']
        consumer_secret = settings.PAYMENT_CONFIG['MPESA_CONSUMER_SECRET']

        auth_string = f"{consumer_key}:{consumer_secret}"
        auth_bytes = auth_string.encode('utf-8')
        auth_base64 = base64.b64encode(auth_bytes).decode('utf-8')

        headers = {
            "Authorization": f"Basic {auth_base64}"
        }

        try:
            response = requests.get(auth_url, headers=headers)
            if response.status_code == 200:
                return response.json().get('access_token')
        except Exception as e:
            print(f"Error getting M-Pesa token: {e}")

        return None

    def generate_mpesa_password(self, business_shortcode, passkey, timestamp):
        """Generate M-Pesa password for STK push"""
        import base64
        data_string = f"{business_shortcode}{passkey}{timestamp}"
        return base64.b64encode(data_string.encode()).decode()


class DonationReportViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Donation Reports"""
    queryset = DonationReport.objects.all()
    serializer_class = DonationReportSerializer

    @action(detail=False, methods=['get'])
    def summary_by_type(self, request):
        """Get donation summary by type"""
        from django.db.models import Sum, Count
        
        summary = {}
        for dtype in DonationType.objects.filter(is_active=True):
            data = DonationReport.objects.filter(donation_type=dtype).aggregate(
                total=Sum('total_amount'),
                count=Sum('number_of_donations')
            )
            summary[dtype.get_name_display()] = {
                'total_amount': data['total'] or 0,
                'count': data['count'] or 0
            }
        
        return Response(summary)
