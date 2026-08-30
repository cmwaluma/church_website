from django.urls import path, include
from rest_framework.routers import DefaultRouter
from payments.views import (
    PaymentMethodViewSet, DonationTypeViewSet, DonationViewSet,
    MpesaTransactionViewSet, DonationReportViewSet
)

router = DefaultRouter()
router.register(r'payment-methods', PaymentMethodViewSet, basename='payment-method')
router.register(r'donation-types', DonationTypeViewSet, basename='donation-type')
router.register(r'donations', DonationViewSet, basename='donation')
router.register(r'mpesa-transactions', MpesaTransactionViewSet, basename='mpesa-transaction')
router.register(r'donation-reports', DonationReportViewSet, basename='donation-report')

urlpatterns = [
    path('', include(router.urls)),
]
