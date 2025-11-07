from django.urls import path
from .views import (
    CustomerListCreateAPIView,
    CustomerDetailAPIView,
    ExternalAPIFetchView,
    CustomerStatsAPIView,
)

urlpatterns = [
    path('customers/', CustomerListCreateAPIView.as_view(), name='customer-list-create'),
    path('customers/<int:pk>/', CustomerDetailAPIView.as_view(), name='customer-detail'),
    path('customers/fetch_external/', ExternalAPIFetchView.as_view(), name='fetch-external'),
    path('customers/created_count_by_day/', CustomerStatsAPIView.as_view(), name='customer-stats'),
]
