# REST API Documentation

Complete API endpoints for the Church Management System.

## Base URL

```
http://localhost:8000/api/
http://yourdomain.com/api/  (Production)
```

---

## 📖 Core API Endpoints

### 1. Parish Information

**Get Parish Info**
```
GET /api/parish/
```

Response:
```json
{
  "id": 1,
  "name": "ACK St. Agnes Zebra Parish",
  "description": "A vibrant Anglican Church community...",
  "address": "Zebra, Nairobi",
  "phone": "+254712345678",
  "email": "info@stakagneszebra.org",
  "website": "www.stakagneszebra.org",
  "latitude": "-1.2921",
  "longitude": "36.8219"
}
```

---

### 2. Clergy Management

**List All Clergy**
```
GET /api/clergy/
```

Query Parameters:
- `search=name` - Search by name
- `page=1` - Pagination

Response:
```json
{
  "count": 3,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Rev. Canon John Kipchoge",
      "position": "priest",
      "position_display": "Priest",
      "bio": "Senior priest with 20 years of experience",
      "email": "john@church.org",
      "phone": "+254712345678",
      "image": "http://localhost:8000/media/clergy/john.jpg",
      "order": 0,
      "is_active": true
    }
  ]
}
```

**Get Single Clergy**
```
GET /api/clergy/{id}/
```

---

### 3. Sermons

**List All Sermons**
```
GET /api/sermons/
```

Query Parameters:
- `search=title` - Search by title
- `ordering=-date_preached` - Sort by date
- `page=1` - Pagination

**Get Featured Sermons**
```
GET /api/sermons/featured/
```

**Get Single Sermon**
```
GET /api/sermons/{id}/
```

**Increment Sermon Views**
```
POST /api/sermons/{id}/increment_views/
```

Response:
```json
{
  "views": 145
}
```

Response Body:
```json
{
  "id": 1,
  "title": "Faith in Action",
  "description": "A powerful sermon about putting faith into practice...",
  "preacher": 1,
  "preacher_name": "Rev. Canon John Kipchoge",
  "bible_reference": "James 2:24-26",
  "date_preached": "2024-04-03",
  "audio_file": "http://localhost:8000/media/sermons/audio/faith.mp3",
  "video_url": "https://youtube.com/watch?v=...",
  "thumbnail": "http://localhost:8000/media/sermons/thumbnails/faith.jpg",
  "featured": true,
  "views": 145
}
```

---

### 4. Events

**List All Events**
```
GET /api/events/
```

Query Parameters:
- `search=title` - Search by title
- `page=1` - Pagination

**Get Upcoming Events**
```
GET /api/events/upcoming/
```

**Get Featured Events**
```
GET /api/events/featured/
```

**Get Single Event**
```
GET /api/events/{id}/
```

Response:
```json
{
  "id": 1,
  "title": "Youth Fellowship Retreat",
  "description": "A weekend of fellowship, worship, and spiritual growth...",
  "event_type": "retreat",
  "event_type_display": "Retreat",
  "date": "2024-04-10T09:00:00Z",
  "location": "Parish Hall",
  "image": "http://localhost:8000/media/events/retreat.jpg",
  "organizer": "Youth Team",
  "max_attendees": 50,
  "registration_open": true,
  "featured": true
}
```

---

### 5. Family Members

**List Family Members**
```
GET /api/family-members/
```

Query Parameters:
- `search=name` - Search by name

Response:
```json
{
  "results": [
    {
      "id": 1,
      "first_name": "John",
      "last_name": "Kipchoge",
      "email": "john@example.com",
      "phone": "+254712345678",
      "date_of_birth": "1980-05-15",
      "gender": "M",
      "gender_display": "Male",
      "address": "Nairobi",
      "occupation": "Teacher",
      "member_id": "MEM-john-kipchoge-1712145600",
      "is_active": true,
      "join_date": "2024-04-03"
    }
  ]
}
```

---

### 6. Families

**List Families**
```
GET /api/families/
```

**Get Single Family**
```
GET /api/families/{id}/
```

Response:
```json
{
  "id": 1,
  "name": "Kipchoge Family",
  "head_of_family": 1,
  "head_of_family_name": "John",
  "members": [
    {
      "id": 1,
      "first_name": "John",
      "last_name": "Kipchoge",
      ...
    },
    {
      "id": 2,
      "first_name": "Mary",
      "last_name": "Kipchoge",
      ...
    }
  ],
  "address": "Zebra, Nairobi",
  "phone": "+254712345678",
  "email": "kipchoge@example.com",
  "is_active": true
}
```

---

### 7. Announcements

**List Announcements**
```
GET /api/announcements/
```

Response:
```json
{
  "results": [
    {
      "id": 1,
      "title": "Sunday Service",
      "content": "Join us every Sunday at 8:00 AM and 10:30 AM for Holy Communion",
      "image": null,
      "priority": 0,
      "is_active": true,
      "expiry_date": null,
      "created_at": "2024-04-03T10:00:00Z"
    }
  ]
}
```

---

### 8. Contact Messages

**Create Contact Message**
```
POST /api/contacts/
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "+254712345678",
  "subject": "Prayer Request",
  "message": "Please pray for my family..."
}
```

**Get Unread Messages**
```
GET /api/contacts/unread/
```

**Mark as Read**
```
POST /api/contacts/{id}/mark_as_read/
```

---

## 💳 Payment API Endpoints

### Base URL
```
http://localhost:8000/api/payments/
```

---

### 1. Donation Types

**List Donation Types**
```
GET /payments/donation-types/
```

Response:
```json
{
  "results": [
    {
      "id": 1,
      "name": "tithe",
      "name_display": "Tithe",
      "description": "10% of your income",
      "percentage_allocation": 10.00,
      "is_active": true
    },
    {
      "id": 2,
      "name": "offering",
      "name_display": "Offering",
      "description": "Voluntary offering during service",
      "percentage_allocation": 0.00,
      "is_active": true
    }
  ]
}
```

---

### 2. Payment Methods

**List Payment Methods**
```
GET /payments/payment-methods/
```

Response:
```json
{
  "results": [
    {
      "id": 1,
      "name": "Tithes & Offerings",
      "method_type": "mpesa",
      "method_type_display": "M-Pesa",
      "till_number": "174379",
      "account_number": null,
      "account_name": null,
      "bank_name": null,
      "description": "M-Pesa till for tithes",
      "is_active": true
    },
    {
      "id": 2,
      "name": "Building Fund",
      "method_type": "mpesa",
      "method_type_display": "M-Pesa",
      "till_number": "374379",
      "description": "M-Pesa till for building projects",
      "is_active": true
    }
  ]
}
```

---

### 3. Donations

**List All Donations**
```
GET /payments/donations/
```

**Get Recent Donations**
```
GET /payments/donations/recent_donations/
```

**Get Donation Statistics**
```
GET /payments/donations/statistics/
```

Response:
```json
{
  "total_amount": 150000,
  "total_count": 45,
  "average_donation": 3333.33
}
```

**Get Donations by Type**
```
GET /payments/donations/by_type/?type=tithe
```

Response:
```json
{
  "Tithe": {
    "amount": 100000,
    "count": 30
  },
  "Offering": {
    "amount": 50000,
    "count": 15
  }
}
```

**Create Donation**
```
POST /payments/donations/
Content-Type: application/json

{
  "donation_type": 1,
  "amount": "1000",
  "currency": "KES",
  "donor_name": "John Doe",
  "donor_phone": "+254712345678",
  "donor_family": null,
  "payment_method": 1,
  "anonymous": false,
  "notes": "For building fund"
}
```

Response:
```json
{
  "id": 1,
  "donation_type": 1,
  "donation_type_name": "Tithe",
  "amount": "1000.00",
  "currency": "KES",
  "donor_name": "John Doe",
  "donor_phone": "+254712345678",
  "payment_method": 1,
  "payment_method_name": "Tithes & Offerings",
  "receipt_number": "REC-1712145600-5432",
  "status": "pending",
  "status_display": "Pending",
  "transaction_date": "2024-04-03T10:00:00Z"
}
```

---

### 4. M-Pesa Transactions

**Initiate M-Pesa Payment (STK Push)**
```
POST /payments/mpesa-transactions/initiate_payment/
Content-Type: application/json

{
  "amount": 100,
  "phone_number": "254712345678",
  "till_number": "174379",
  "donation_type": "tithe",
  "donor_name": "John Doe"
}
```

Response (Success):
```json
{
  "success": true,
  "message": "STK push sent successfully",
  "checkout_request_id": "ws_CO_DMZ_123456_01042024_123456",
  "donation_id": 1,
  "mpesa_message": "Enter your M-Pesa PIN to authorize this transaction."
}
```

**M-Pesa Callback** (Automatic - called by Safaricom)
```
POST /payments/mpesa-callback/
Content-Type: application/json

{
  "Body": {
    "stkCallback": {
      "MerchantRequestID": "29115-34620561-1",
      "CheckoutRequestID": "ws_CO_DMZ_123456_01042024_123456",
      "ResultCode": 0,
      "ResultDesc": "The service request has been processed successfully.",
      "CallbackMetadata": {
        "Item": [
          {
            "Name": "Amount",
            "Value": 100
          },
          {
            "Name": "MpesaReceiptNumber",
            "Value": "LHG31AL8H2"
          },
          {
            "Name": "TransactionDate",
            "Value": 20240403123456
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

**Get M-Pesa Transactions**
```
GET /payments/mpesa-transactions/
```

**Get Single M-Pesa Transaction**
```
GET /payments/mpesa-transactions/{id}/
```

---

### 5. Donation Reports

**List Donation Reports**
```
GET /payments/donation-reports/
```

**Get Summary by Type**
```
GET /payments/donation-reports/summary_by_type/
```

Response:
```json
{
  "Tithe": {
    "total_amount": 100000,
    "count": 30
  },
  "Offering": {
    "total_amount": 50000,
    "count": 15
  },
  "Donation": {
    "total_amount": 25000,
    "count": 5
  }
}
```

---

## 🧪 Testing with cURL

### Example: Get all serialized sermons
```bash
curl -X GET http://localhost:8000/api/sermons/
```

### Example: Create a contact message
```bash
curl -X POST http://localhost:8000/api/contacts/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "subject": "Question",
    "message": "I have a question..."
  }'
```

### Example: Initiate M-Pesa payment
```bash
curl -X POST http://localhost:8000/api/payments/mpesa-transactions/initiate_payment/ \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 100,
    "phone_number": "254712345678",
    "till_number": "174379",
    "donation_type": "tithe",
    "donor_name": "John Doe"
  }'
```

---

## 🧪 Testing with JavaScript/Fetch API

```javascript
// Get all clergy
fetch('http://localhost:8000/api/clergy/')
  .then(response => response.json())
  .then(data => console.log(data));

// Create a donation
fetch('http://localhost:8000/api/payments/donations/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    donation_type: 1,
    amount: '1000',
    donor_name: 'John Doe',
    payment_method: 1
  })
})
  .then(response => response.json())
  .then(data => console.log(data));
```

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 400 | Bad Request - Invalid parameters |
| 404 | Not Found - Resource not found |
| 500 | Server Error - Server issue |

---

## Pagination

All list endpoints support pagination:

```
?page=1          # Get page 1
?page=2          # Get page 2
```

Response:
```json
{
  "count": 100,
  "next": "http://localhost:8000/api/sermons/?page=2",
  "previous": null,
  "results": [...]
}
```

---

## Filtering & Searching

Search parameters:
```
?search=faith    # Search 'faith' in searchable fields
?ordering=-date  # Sort by date descending
```

---

## Error Responses

```json
{
  "error": "Invalid donation type",
  "detail": "The specified donation type does not exist"
}
```

---

## Rate Limiting

Currently no rate limiting. For production, add:

```python
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/hour',
        'user': '1000/hour'
    }
}
```

---

## Authentication

Currently, the API allows anonymous access. To add authentication:

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ]
}
```

---

**Last Updated**: 2024
**API Version**: 1.0
