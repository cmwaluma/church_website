"""
M-Pesa Payment Utility Functions
Handles M-Pesa payment processing and status checking
"""

from django.conf import settings
from payments.models import PaymentMethod, MpesaTransaction, Donation
import requests
import base64
from datetime import datetime


class MpesaPaymentHandler:
    """Handle M-Pesa payment operations"""
    
    def __init__(self):
        self.config = settings.PAYMENT_CONFIG
        self.sandbox = self.config.get('ENABLE_SANDBOX', True)
        self.base_url = self.config['MPESA_SANDBOX_URL'] if self.sandbox else self.config['MPESA_LIVE_URL']
        
    def get_paybill_info(self):
        """Get M-Pesa paybill configuration"""
        return {
            'paybill_number': self.config.get('MPESA_PAYBILL_NUMBER', '400222'),
            'account_number': self.config.get('MPESA_ACCOUNT_NUMBER', '34278'),
            'business_name': 'ACK St. Agnes Zebra Parish',
        }
    
    def get_access_token(self):
        """
        Get M-Pesa access token
        Requires MPESA_CONSUMER_KEY and MPESA_CONSUMER_SECRET to be set in settings
        """
        auth_url = f"{self.base_url}/oauth/v1/generate?grant_type=client_credentials"
        
        consumer_key = self.config.get('MPESA_CONSUMER_KEY', 'your-consumer-key')
        consumer_secret = self.config.get('MPESA_CONSUMER_SECRET', 'your-consumer-secret')
        
        # Check if credentials are set
        if consumer_key == 'your-consumer-key' or consumer_secret == 'your-consumer-secret':
            raise ValueError(
                'M-Pesa API credentials not configured. '
                'Please set MPESA_CONSUMER_KEY and MPESA_CONSUMER_SECRET in settings.py'
            )
        
        auth_string = f"{consumer_key}:{consumer_secret}"
        auth_bytes = auth_string.encode('utf-8')
        auth_base64 = base64.b64encode(auth_bytes).decode('utf-8')
        
        headers = {
            "Authorization": f"Basic {auth_base64}"
        }
        
        try:
            response = requests.get(auth_url, headers=headers, timeout=10)
            if response.status_code == 200:
                return response.json().get('access_token')
            else:
                raise Exception(f"Failed to get access token: {response.text}")
        except Exception as e:
            raise Exception(f"Error getting M-Pesa access token: {str(e)}")
    
    def generate_password(self, business_shortcode, passkey, timestamp):
        """Generate M-Pesa password for STK push"""
        data_string = f"{business_shortcode}{passkey}{timestamp}"
        return base64.b64encode(data_string.encode()).decode()
    
    def validate_phone_number(self, phone_number):
        """Validate and format M-Pesa phone number (Kenya format)"""
        # Remove any non-digit characters
        phone = ''.join(filter(str.isdigit, phone_number))
        
        # Convert to 254 format if needed
        if phone.startswith('0'):
            phone = '254' + phone[1:]
        elif not phone.startswith('254'):
            phone = '254' + phone
        
        # Validate length (11-12 digits)
        if len(phone) < 11 or len(phone) > 12:
            raise ValueError(f"Invalid phone number format: {phone_number}")
        
        return phone
    
    def get_mpesa_payment_method(self):
        """Get or create M-Pesa payment method"""
        paybill_info = self.get_paybill_info()
        
        payment_method, created = PaymentMethod.objects.get_or_create(
            method_type='mpesa',
            defaults={
                'name': 'M-Pesa Paybill',
                'till_number': paybill_info['paybill_number'],
                'account_number': paybill_info['account_number'],
                'account_name': paybill_info['business_name'],
                'description': f"Pay via M-Pesa to paybill {paybill_info['paybill_number']} account {paybill_info['account_number']}",
                'is_active': True,
            }
        )
        
        return payment_method
    
    def initiate_stk_push(self, phone_number, amount, donation, account_ref=''):
        """
        Initiate M-Pesa STK push payment
        
        Args:
            phone_number: Customer phone number (e.g., 254712345678)
            amount: Payment amount (KES)
            donation: Donation object
            account_ref: Account reference (default: Donation-{id})
        
        Returns:
            dict: Response data including checkout_request_id
        """
        try:
            # Validate and format phone number
            phone_number = self.validate_phone_number(phone_number)
            
            # Get access token
            access_token = self.get_access_token()
            
            # Get paybill info
            paybill_info = self.get_paybill_info()
            business_shortcode = self.config.get('MPESA_BUSINESS_SHORTCODE', paybill_info['paybill_number'])
            passkey = self.config.get('MPESA_PASSKEY')
            
            # Generate timestamp and password
            timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
            password = self.generate_password(business_shortcode, passkey, timestamp)
            
            # Prepare payload
            account_reference = account_ref or f"Donation-{donation.id}"
            transaction_desc = f"{donation.donation_type.get_name_display()} - {donation.donor_name}"
            
            payload = {
                "BusinessShortCode": business_shortcode,
                "Password": password,
                "Timestamp": timestamp,
                "TransactionType": "CustomerPayBillOnline",
                "Amount": int(amount),
                "PartyA": phone_number,
                "PartyB": business_shortcode,
                "PhoneNumber": phone_number,
                "CallBackURL": self.config.get('CALLBACK_URL', 'http://localhost:8000/api/payments/mpesa-callback/'),
                "AccountReference": account_reference,
                "TransactionDesc": transaction_desc
            }
            
            # Make request
            api_url = f"{self.base_url}/mpesa/stkpush/v1/processrequest"
            headers = {
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
            }
            
            response = requests.post(api_url, json=payload, headers=headers, timeout=10)
            response_data = response.json()
            
            if response.status_code == 200 and response_data.get('ResponseCode') == '0':
                # Create M-Pesa transaction record
                mpesa_txn = MpesaTransaction.objects.create(
                    merchant_request_id=response_data.get('MerchantRequestID', ''),
                    checkout_request_id=response_data.get('CheckoutRequestID', ''),
                    response_code=response_data.get('ResponseCode', ''),
                    response_description=response_data.get('ResponseDescription', ''),
                    customer_message=response_data.get('CustomerMessage', ''),
                    amount=amount,
                    phone_number=phone_number,
                    till_number=business_shortcode,
                    donation=donation,
                    status='pending'
                )
                
                return {
                    'success': True,
                    'message': 'STK push sent successfully',
                    'checkout_request_id': response_data.get('CheckoutRequestID'),
                    'customer_message': response_data.get('CustomerMessage'),
                    'mpesa_transaction_id': mpesa_txn.id,
                }
            else:
                return {
                    'success': False,
                    'message': response_data.get('errorMessage', 'Payment initiation failed'),
                    'error': response_data
                }
        
        except ValueError as e:
            return {
                'success': False,
                'message': str(e)
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error: {str(e)}'
            }
    
    def check_transaction_status(self, checkout_request_id):
        """Check status of M-Pesa transaction"""
        try:
            mpesa_txn = MpesaTransaction.objects.get(checkout_request_id=checkout_request_id)
            return {
                'status': mpesa_txn.status,
                'amount': str(mpesa_txn.amount),
                'phone_number': mpesa_txn.phone_number,
                'receipt_code': mpesa_txn.mpesa_receipt_code,
                'message': mpesa_txn.response_description
            }
        except MpesaTransaction.DoesNotExist:
            return {
                'status': 'not_found',
                'message': 'Transaction not found'
            }


# Convenience functions
def get_mpesa_handler():
    """Get M-Pesa payment handler instance"""
    return MpesaPaymentHandler()


def get_paybill_info():
    """Get M-Pesa paybill and account information"""
    handler = MpesaPaymentHandler()
    return handler.get_paybill_info()


def validate_mpesa_credentials():
    """Check if M-Pesa credentials are properly configured"""
    config = settings.PAYMENT_CONFIG
    
    consumer_key = config.get('MPESA_CONSUMER_KEY')
    consumer_secret = config.get('MPESA_CONSUMER_SECRET')
    
    if consumer_key == 'your-consumer-key' or consumer_secret == 'your-consumer-secret':
        return {
            'valid': False,
            'message': 'M-Pesa API credentials not configured',
            'required_settings': [
                'MPESA_CONSUMER_KEY',
                'MPESA_CONSUMER_SECRET',
                'CALLBACK_URL'
            ]
        }
    
    return {
        'valid': True,
        'message': 'M-Pesa credentials are configured',
        'paybill': config.get('MPESA_PAYBILL_NUMBER'),
        'account': config.get('MPESA_ACCOUNT_NUMBER'),
    }
