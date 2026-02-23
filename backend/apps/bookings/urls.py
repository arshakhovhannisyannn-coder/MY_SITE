from django.urls import path
from .views import (
    EventListCreateView, EventDetailView, BookingListCreateView,
    BookingDetailView, CustomerBookingsView, ProviderBookingsView,
    update_booking_status
)

urlpatterns = [
    # Events
    path('events/', EventListCreateView.as_view(), name='event_list_create'),
    path('events/<int:pk>/', EventDetailView.as_view(), name='event_detail'),

    # Bookings
    path('', BookingListCreateView.as_view(), name='booking_list_create'),
    path('<int:pk>/', BookingDetailView.as_view(), name='booking_detail'),
    path('<int:booking_id>/status/', update_booking_status, name='update_booking_status'),

    # Filtered bookings
    path('customer/', CustomerBookingsView.as_view(), name='customer_bookings'),
    path('provider/', ProviderBookingsView.as_view(), name='provider_bookings'),
]
