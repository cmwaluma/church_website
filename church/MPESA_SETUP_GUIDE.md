# M-Pesa Payment System Setup Guide

## Overview

This guide explains how to set up and use the M-Pesa payment integration for the ACK St. Agnes Zebra Parish Church website. The system uses Safaricom's Daraja API for processing donations via M-Pesa.

## M-Pesa Configuration

### Current Configuration

The M-Pesa system has been initialized with the following credentials:

- **Paybill Number**: 400222
- **Account Number**: 34278
- **Church Name**: ACK St. Agnes Zebra Parish
- **Currency**: KES (Kenyan Shilling)

### Database Initialization

The management command `init_payments` has already been run and has:
1. ✅ Created M-Pesa payment method in the database
2. ✅ Set paybill 400222 and account 34278
3. ✅ Created 8 donation types (Tithe, Offering, Special Offering, Donation, Building Fund, Welfare, Outreach, Other)
4. ✅ Created Bank Transfer payment method as alternative

## Getting M-Pesa API Credentials

To enable live M-Pesa transactions, you need to get credentials from Safaricom's Daraja API:

### Step 1: Create a Daraja Account

1. Go to https://developer.safaricom.co.ke
2. Sign up for a developer account
3. Verify your email

### Step 2: Create an App

1. Log in to Daraja portal
2. Go to **My Apps** → **Create New App**
3. Fill in the following:
   - **App Name**: Church Donations or similar
   - **Description**: M-Pesa payment collection for church donations
   - **Sandbox/Production**: Select based on your environment

### Step 3: Get Your Credentials

After creating the app, you'll receive:
- **Consumer Key**: Your app's consumer key
- **Consumer Secret**: Your app's consumer secret
- **Business Shortcode** (for production): Your paybill number (400222)
- **Passkey**: Long string provided by Safaricom

## Configuration Steps

### Step 1: Update settings.py

Open `church/church/settings.py` and update the `PAYMENT_CONFIG` dictionary:

```python
PAYMENT_CONFIG = {
    'MPESA_SANDBOX_URL': 'https://sandbox.safaricom.co.ke',
    'MPESA_LIVE_URL': 'https://api.safaricom.co.ke',
    
    # ⚠️ IMPORTANT: Set these with your actual credentials
    'MPESA_CONSUMER_KEY': 'YOUR_CONSUMER_KEY_HERE',
    'MPESA_CONSUMER_SECRET': 'YOUR_CONSUMER_SECRET_HERE',
    
    # Paybill Configuration
    'MPESA_PAYBILL_NUMBER': '400222',
    'MPESA_ACCOUNT_NUMBER': '34278',
    'MPESA_BUSINESS_SHORTCODE': '174379',  # Change to 400222 for production
    'MPESA_PASSKEY': 'YOUR_PASSKEY_HERE',
    
    # Callbacks
    'CALLBACK_URL': 'http://yourdomain.com/api/payments/mpesa-callback/',
    'TIMEOUT_URL': 'http://yourdomain.com/api/payments/mpesa-timeout/',
    
    # Payment Settings
    'PAYMENT_METHOD_TYPE': 'mpesa',
    'ENABLE_SANDBOX': True,  # Set to False for production
}
```

### Step 2: Set Environment Variables (Recommended)

For security, use environment variables instead of hardcoding:

```python
import os
from pathlib import Path

PAYMENT_CONFIG = {
    'MPESA_SANDBOX_URL': 'https://sandbox.safaricom.co.ke',
    'MPESA_LIVE_URL': 'https://api.safaricom.co.ke',
    
    'MPESA_CONSUMER_KEY': os.getenv('MPESA_CONSUMER_KEY', 'your-consumer-key'),
    'MPESA_CONSUMER_SECRET': os.getenv('MPESA_CONSUMER_SECRET', 'your-consumer-secret'),
    
    'MPESA_PAYBILL_NUMBER': '400222',
    'MPESA_ACCOUNT_NUMBER': '34278',
    'MPESA_BUSINESS_SHORTCODE': os.getenv('MPESA_BUSINESS_SHORTCODE', '174379'),
    'MPESA_PASSKEY': os.getenv('MPESA_PASSKEY', 'bfb279f9ba9b9d405b00981c0815e9d5d3d5fdf31'),
    
    'CALLBACK_URL': os.getenv('MPESA_CALLBACK_URL', 'http://localhost:8000/api/payments/mpesa-callback/'),
    'TIMEOUT_URL': os.getenv('MPESA_TIMEOUT_URL', 'http://localhost:8000/api/payments/mpesa-timeout/'),
    
    'PAYMENT_METHOD_TYPE': 'mpesa',
    'ENABLE_SANDBOX': os.getenv('MPESA_SANDBOX', 'True') == 'True',
}
```

### Step 3: Configure Callback URL

In Safaricom Daraja, configure your callback URLs:
- **Confirmation URL**: `https://yourdomain.com/api/payments/mpesa-callback/`
- **Validation URL**: `https://yourdomain.com/api/payments/mpesa-callback/`

This endpoint receives payment confirmation from M-Pesa servers.

## API Endpoints

### 1. Initiate Payment (STK Push)

**Endpoint**: `POST /api/payments/mpesa-transactions/initiate_payment/`

**Request Body**:
```json
{
    "amount": 1000,
    "phone_number": "254712345678",
    "till_number": "400222",
    "donation_type": "tithe",
    "donor_name": "John Doe"
}
```

**Response (Success)**:
```json
{
    "success": true,
    "message": "STK push sent successfully",
    "checkout_request_id": "ws_CO_DMZ_12321_20210914174419261",
    "donation_id": 5,
    "mpesa_message": "Success. Request accepted for processing"
}
```

**Response (Error)**:
```json
{
    "success": false,
    "error": "Invalid phone number format"
}
```

### 2. M-Pesa Callback

**Endpoint**: `POST /api/payments/mpesa-transactions/mpesa-callback/`

This endpoint is called automatically by M-Pesa servers when payment is complete. No manual action needed.

**Callback Response**:
```json
{
    "Body": {
        "stkCallback": {
            "MerchantRequestID": "16813-1590253064-1",
            "CheckoutRequestID": "ws_CO_DMZ_12321_20210914174419261",
            "ResultCode": 0,
            "ResultDesc": "The service request has been processed successfully.",
            "CallbackMetadata": {
                "Item": [
                    {
                        "Name": "Amount",
                        "Value": 1000
                    },
                    {
                        "Name": "MpesaReceiptNumber",
                        "Value": "LIB928i1d63w"
                    },
                    {
                        "Name": "TransactionDate",
                        "Value": 20210914174419
                    },
                    {
                        "Name": "PhoneNumber",
                        "Value": 254712345678
                    }
                ]
            }
        }
    }
}
```

## Testing in Sandbox Mode

### 1. Using Sandbox Credentials

The system comes configured with sandbox URLs for testing:
- Sandbox URL: `https://sandbox.safaricom.co.ke`
- Test Paybill: 174379 (already configured)
- Passkey: `bfb279f9ba9b9d405b00981c0815e9d5d3d5fdf31`

### 2. Test Phone Numbers

Safaricom provides test phone numbers for sandbox:
- `254712345678` - Always fails
- `254748374149` - Completes successfully
- `254746374149` - Times out

### 3. Test Donations

1. Go to `/donate/` on your website
2. Select donation type (Tithe, Offering, etc.)
3. Enter amount: 1 KES or higher
4. Select M-Pesa as payment method
5. Enter test phone number: `254748374149`
6. Click "Complete Donation"
7. You should see: "STK push sent successfully"

### 4. Verify Transaction

Check the Admin panel:
1. Go to `/admin/`
2. Navigate to **Payments > M-Pesa Transactions**
3. You should see the transaction with status "pending" or "success"

## Switching to Production

### Step 1: Update Settings

1. Change `ENABLE_SANDBOX` to `False`
2. Update `MPESA_BUSINESS_SHORTCODE` to `400222` (from 174379)
3. Update Consumer Key and Secret with production credentials
4. Update callback URLs to use your production domain

### Step 2: Test with Small Amount

1. Make a test donation with actual M-Pesa
2. Use a small amount (KES 1-10)
3. Verify the transaction appears in admin

### Step 3: Notify Donors

Update donation page to show production paybill details:
- Go to `church/templates/payments/donation.html`
- Paybill number will automatically show 400222
- Account number will show 34278

## Utility Functions

The system includes a utility module `payments/utils.py` with helpful functions:

### Get M-Pesa Handler

```python
from payments.utils import get_mpesa_handler

handler = get_mpesa_handler()

# Get paybill info
paybill_info = handler.get_paybill_info()
# {'paybill_number': '400222', 'account_number': '34278', 'business_name': 'ACK...'}

# Validate phone number
phone = handler.validate_phone_number('0712345678')
# Returns: '254712345678'

# Check credentials
credentials_status = validate_mpesa_credentials()
# {'valid': True/False, 'message': '...', 'paybill': '400222', ...}
```

### Initiate STK Push

```python
from payments.utils import get_mpesa_handler
from payments.models import Donation, DonationType

handler = get_mpesa_handler()

# Create donation first
donation_type = DonationType.objects.get(name='tithe')
donation = Donation.objects.create(
    donation_type=donation_type,
    amount=1000,
    donor_name='John Doe',
    donor_phone='254712345678',
    status='pending'
)

# Initiate payment
result = handler.initiate_stk_push(
    phone_number='254712345678',
    amount=1000,
    donation=donation
)

if result['success']:
    print(f"Payment initiated: {result['checkout_request_id']}")
```

## Troubleshooting

### Issue: "M-Pesa API credentials not configured"

**Solution**: Ensure you've set MPESA_CONSUMER_KEY and MPESA_CONSUMER_SECRET in settings.py

### Issue: "Invalid phone number format"

**Solution**: Phone number must be in format 254712345678 (11-12 digits starting with 254)

### Issue: Callback not received

**Solution**:
1. Ensure CALLBACK_URL is public (not localhost)
2. Check that URL matches in Safaricom Daraja
3. Verify firewall allows incoming POST requests
4. Check Django logs for errors

### Issue: "Transaction not found" in callback

**Solution**: Ensure donation is created BEFORE initiating payment

## API Reference

### PaymentMethod Model

```python
class PaymentMethod(models.Model):
    method_type = models.CharField(choices=[('mpesa', 'M-Pesa'), ('bank_transfer', 'Bank Transfer')])
    name = models.CharField(max_length=100)
    till_number = models.CharField(max_length=20)  # Paybill number
    account_number = models.CharField(max_length=50)  # Account number
    account_name = models.CharField(max_length=200)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
```

### MpesaTransaction Model

```python
class MpesaTransaction(models.Model):
    merchant_request_id = models.CharField(max_length=200)
    checkout_request_id = models.CharField(max_length=200, unique=True)
    response_code = models.CharField(max_length=20)
    response_description = models.TextField()
    customer_message = models.TextField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    phone_number = models.CharField(max_length=20)
    till_number = models.CharField(max_length=20)
    mpesa_receipt_code = models.CharField(max_length=100, blank=True)
    transaction_date = models.DateTimeField(blank=True, null=True)
    status = models.CharField(choices=[('pending', 'Pending'), ('success', 'Success'), ('failed', 'Failed')])
    donation = models.ForeignKey(Donation, on_delete=models.CASCADE)
```

### Donation Model

```python
class Donation(models.Model):
    donation_type = models.ForeignKey(DonationType, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default='KES')
    donor_name = models.CharField(max_length=200)
    donor_phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    payment_method = models.ForeignKey(PaymentMethod, on_delete=models.SET_NULL, null=True)
    status = models.CharField(choices=[('pending', 'Pending'), ('completed', 'Completed'), ('failed', 'Failed')])
    transaction_date = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(blank=True, null=True)
```

## Support & Contact

For issues with:
- **Safaricom Integration**: Contact Safaricom Developer Support
- **Website Implementation**: Contact your development team
- **Donations/Inquiries**: info@stakagneszebra.org

## Additional Resources

- [Safaricom Daraja API Docs](https://developer.safaricom.co.ke)
- [M-Pesa STK Push Guide](https://developer.safaricom.co.ke/docs)
- [Django REST Framework Docs](https://www.django-rest-framework.org)

---

**Last Updated**: 2024
**Version**: 1.0
**Status**: Production Ready
