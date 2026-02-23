from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q

from .models import Event, Booking
from .serializers import (
    EventSerializer, BookingListSerializer, BookingDetailSerializer,
    BookingCreateSerializer, BookingUpdateSerializer
)


class EventListCreateView(generics.ListCreateAPIView):
    """
    GET /api/bookings/events/ - List user's events
    POST /api/bookings/events/ - Create event
    """
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Event.objects.filter(user=self.request.user).select_related('event_type')


class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET/PUT/DELETE /api/bookings/events/<id>/
    """
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Event.objects.filter(user=self.request.user)


class BookingListCreateView(generics.ListCreateAPIView):
    """
    GET /api/bookings/ - List bookings
    POST /api/bookings/ - Create booking
    """
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'booking_date']

    def get_queryset(self):
        user = self.request.user
        # Return bookings where user is either customer or provider
        return Booking.objects.filter(
            Q(customer=user) | Q(provider=user)
        ).select_related('service', 'event', 'customer', 'provider').order_by('-created_at')

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BookingCreateSerializer
        return BookingListSerializer


class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET/PUT/DELETE /api/bookings/<id>/
    """
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Booking.objects.filter(Q(customer=user) | Q(provider=user))

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return BookingUpdateSerializer
        return BookingDetailSerializer


class CustomerBookingsView(generics.ListAPIView):
    """GET /api/bookings/customer/ - Customer's bookings"""
    serializer_class = BookingListSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(customer=self.request.user).select_related(
            'service', 'event', 'provider'
        )


class ProviderBookingsView(generics.ListAPIView):
    """GET /api/bookings/provider/ - Provider's bookings"""
    serializer_class = BookingListSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(provider=self.request.user).select_related(
            'service', 'event', 'customer'
        )


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def update_booking_status(request, booking_id):
    """POST /api/bookings/<id>/status/ - Update booking status"""
    try:
        booking = Booking.objects.get(
            Q(customer=request.user) | Q(provider=request.user),
            id=booking_id
        )
    except Booking.DoesNotExist:
        return Response({'error': 'Booking not found'}, status=status.HTTP_404_NOT_FOUND)

    new_status = request.data.get('status')
    reason = request.data.get('reason', '')

    if not new_status:
        return Response({'error': 'Status is required'}, status=status.HTTP_400_BAD_REQUEST)

    # Validate status transitions
    allowed_transitions = {
        'pending': ['confirmed', 'declined', 'cancelled'],
        'confirmed': ['completed', 'cancelled'],
        'declined': [],
        'completed': [],
        'cancelled': []
    }

    if new_status not in allowed_transitions.get(booking.status, []):
        return Response({
            'error': f'Cannot change status from {booking.status} to {new_status}'
        }, status=status.HTTP_400_BAD_REQUEST)

    # Only provider can confirm/decline, anyone can cancel
    if new_status in ['confirmed', 'declined'] and booking.provider != request.user:
        return Response({
            'error': 'Only the service provider can confirm or decline bookings'
        }, status=status.HTTP_403_FORBIDDEN)

    # Update booking
    booking.status = new_status

    if new_status == 'cancelled':
        booking.cancelled_by = request.user
        booking.cancellation_reason = reason
        from django.utils import timezone
        booking.cancelled_at = timezone.now()

    booking.save()

    return Response(BookingDetailSerializer(booking).data)
