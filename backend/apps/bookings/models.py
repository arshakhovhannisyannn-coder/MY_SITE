from django.db import models
from apps.users.models import User
from apps.services.models import Service, EventType


class Event(models.Model):
    """
    User's event (wedding, birthday, etc.) that they're booking services for
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='events')
    event_type = models.ForeignKey(EventType, on_delete=models.PROTECT, related_name='events')

    name = models.CharField(max_length=255, help_text="Event name (e.g., John & Jane's Wedding)")
    description = models.TextField(blank=True)
    event_date = models.DateField()
    event_time = models.TimeField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    end_time = models.TimeField(blank=True, null=True)

    location = models.CharField(max_length=500)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100)

    guest_count = models.IntegerField(blank=True, null=True)
    budget = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'events'
        ordering = ['-event_date']

    def __str__(self):
        return f"{self.name} - {self.event_date}"

    @property
    def total_bookings(self):
        """Get total number of bookings for this event"""
        return self.bookings.count()

    @property
    def confirmed_bookings(self):
        """Get number of confirmed bookings"""
        return self.bookings.filter(status='confirmed').count()


class Booking(models.Model):
    """
    Booking linking an event to services
    """
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('declined', 'Declined'),
    )

    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='bookings')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='bookings')
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='customer_bookings')
    provider = models.ForeignKey(User, on_delete=models.CASCADE, related_name='provider_bookings')

    booking_date = models.DateField()
    start_time = models.TimeField(blank=True, null=True)
    end_time = models.TimeField(blank=True, null=True)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    guest_count = models.IntegerField(blank=True, null=True)
    special_requests = models.TextField(blank=True)
    customer_notes = models.TextField(blank=True)
    provider_notes = models.TextField(blank=True)

    quoted_price = models.DecimalField(max_digits=10, decimal_places=2)
    final_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    cancellation_reason = models.TextField(blank=True)
    cancelled_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='cancelled_bookings'
    )
    cancelled_at = models.DateTimeField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    confirmed_at = models.DateTimeField(blank=True, null=True)
    completed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = 'bookings'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['customer', 'status']),
            models.Index(fields=['provider', 'status']),
            models.Index(fields=['booking_date']),
        ]

    def __str__(self):
        return f"Booking #{self.id} - {self.service.title} for {self.event.name}"

    def can_be_reviewed(self):
        """Check if this booking can be reviewed"""
        return self.status == 'completed'


class BookingStatusHistory(models.Model):
    """
    Track status changes for bookings
    """
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='status_history')
    old_status = models.CharField(max_length=10)
    new_status = models.CharField(max_length=10)
    changed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'booking_status_history'
        ordering = ['-created_at']
        verbose_name_plural = 'Booking Status Histories'

    def __str__(self):
        return f"Booking #{self.booking.id}: {self.old_status} → {self.new_status}"
