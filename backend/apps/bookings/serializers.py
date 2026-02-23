from rest_framework import serializers
from .models import Event, Booking, BookingStatusHistory
from apps.services.models import EventType, Service
from apps.services.serializers import ServiceListSerializer, EventTypeSerializer


class EventSerializer(serializers.ModelSerializer):
    event_type = EventTypeSerializer(read_only=True)
    event_type_id = serializers.PrimaryKeyRelatedField(
        queryset=EventType.objects.all(),
        write_only=True,
        source='event_type'
    )
    total_bookings = serializers.ReadOnlyField()
    confirmed_bookings = serializers.ReadOnlyField()

    class Meta:
        model = Event
        fields = [
            'id', 'event_type', 'event_type_id', 'name', 'description',
            'event_date', 'event_time', 'end_date', 'end_time',
            'location', 'city', 'state', 'country', 'guest_count',
            'budget', 'notes', 'total_bookings', 'confirmed_bookings',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class BookingStatusHistorySerializer(serializers.ModelSerializer):
    changed_by_name = serializers.CharField(source='changed_by.get_full_name', read_only=True)

    class Meta:
        model = BookingStatusHistory
        fields = ['id', 'old_status', 'new_status', 'changed_by', 'changed_by_name', 'reason', 'created_at']


class BookingListSerializer(serializers.ModelSerializer):
    """Serializer for listing bookings"""
    service = ServiceListSerializer(read_only=True)
    event_name = serializers.CharField(source='event.name', read_only=True)
    customer_name = serializers.CharField(source='customer.get_full_name', read_only=True)
    provider_name = serializers.CharField(source='provider.get_full_name', read_only=True)
    can_be_reviewed = serializers.SerializerMethodField()

    class Meta:
        model = Booking
        fields = [
            'id', 'event', 'event_name', 'service', 'customer', 'customer_name',
            'provider', 'provider_name', 'booking_date', 'start_time', 'end_time',
            'status', 'quoted_price', 'final_price', 'can_be_reviewed',
            'created_at', 'updated_at'
        ]

    def get_can_be_reviewed(self, obj):
        return obj.can_be_reviewed()


class BookingDetailSerializer(serializers.ModelSerializer):
    """Serializer for booking detail view"""
    service = ServiceListSerializer(read_only=True)
    event = EventSerializer(read_only=True)
    customer_name = serializers.CharField(source='customer.get_full_name', read_only=True)
    provider_name = serializers.CharField(source='provider.get_full_name', read_only=True)
    status_history = BookingStatusHistorySerializer(many=True, read_only=True)
    can_be_reviewed = serializers.SerializerMethodField()
    has_review = serializers.SerializerMethodField()

    class Meta:
        model = Booking
        fields = [
            'id', 'event', 'service', 'customer', 'customer_name',
            'provider', 'provider_name', 'booking_date', 'start_time', 'end_time',
            'status', 'guest_count', 'special_requests', 'customer_notes',
            'provider_notes', 'quoted_price', 'final_price', 'cancellation_reason',
            'cancelled_by', 'cancelled_at', 'status_history', 'can_be_reviewed',
            'has_review', 'created_at', 'updated_at', 'confirmed_at', 'completed_at'
        ]

    def get_can_be_reviewed(self, obj):
        return obj.can_be_reviewed()

    def get_has_review(self, obj):
        return hasattr(obj, 'review')


class BookingCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating bookings"""
    event_id = serializers.PrimaryKeyRelatedField(
        queryset=Event.objects.all(),
        write_only=True,
        source='event'
    )
    service_id = serializers.PrimaryKeyRelatedField(
        queryset=Service.objects.all(),
        write_only=True,
        source='service'
    )

    class Meta:
        model = Booking
        fields = [
            'event_id', 'service_id', 'booking_date', 'start_time', 'end_time',
            'guest_count', 'special_requests', 'quoted_price'
        ]

    def validate(self, attrs):
        event = attrs['event']
        service = attrs['service']
        booking_date = attrs['booking_date']

        # Check if event belongs to user
        request = self.context.get('request')
        if event.user != request.user:
            raise serializers.ValidationError("You can only create bookings for your own events.")

        # Check if service is available on the requested date
        from apps.services.models import ServiceAvailability
        availability = ServiceAvailability.objects.filter(
            service=service,
            date=booking_date,
            status__in=['available', 'blocked']
        ).first()

        if availability and availability.status == 'blocked':
            raise serializers.ValidationError("This service is not available on the selected date.")

        # Check for existing bookings
        existing_booking = Booking.objects.filter(
            service=service,
            booking_date=booking_date,
            status__in=['pending', 'confirmed']
        ).exists()

        if existing_booking:
            raise serializers.ValidationError("This service is already booked for the selected date.")

        return attrs

    def create(self, validated_data):
        validated_data['customer'] = self.context['request'].user
        validated_data['provider'] = validated_data['service'].provider
        validated_data['status'] = 'pending'
        return super().create(validated_data)


class BookingUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating booking status and details"""
    class Meta:
        model = Booking
        fields = [
            'status', 'start_time', 'end_time', 'guest_count',
            'special_requests', 'customer_notes', 'provider_notes',
            'final_price', 'cancellation_reason'
        ]

    def validate_status(self, value):
        """Validate status transitions"""
        instance = self.instance
        current_status = instance.status

        # Define allowed transitions
        allowed_transitions = {
            'pending': ['confirmed', 'declined', 'cancelled'],
            'confirmed': ['completed', 'cancelled'],
            'declined': [],
            'completed': [],
            'cancelled': []
        }

        if value != current_status and value not in allowed_transitions.get(current_status, []):
            raise serializers.ValidationError(
                f"Cannot change status from {current_status} to {value}"
            )

        return value

    def update(self, instance, validated_data):
        # Handle cancellation
        if validated_data.get('status') == 'cancelled' and instance.status != 'cancelled':
            request = self.context.get('request')
            instance.cancelled_by = request.user
            from django.utils import timezone
            instance.cancelled_at = timezone.now()

        return super().update(instance, validated_data)
