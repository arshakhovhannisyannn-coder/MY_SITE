from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from apps.users.models import User


class Notification(models.Model):
    """
    Notifications for users
    """
    NOTIFICATION_TYPES = (
        ('booking_request', 'New Booking Request'),
        ('booking_confirmed', 'Booking Confirmed'),
        ('booking_cancelled', 'Booking Cancelled'),
        ('booking_declined', 'Booking Declined'),
        ('booking_completed', 'Booking Completed'),
        ('new_message', 'New Message'),
        ('new_review', 'New Review'),
        ('review_response', 'Review Response'),
        ('event_reminder', 'Event Reminder'),
        ('payment_received', 'Payment Received'),
        ('profile_update', 'Profile Update'),
        ('system', 'System Notification'),
    )

    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=255)
    message = models.TextField()

    # Generic relation to any model
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, null=True, blank=True)
    object_id = models.PositiveIntegerField(null=True, blank=True)
    content_object = GenericForeignKey('content_type', 'object_id')

    # Action URL (for frontend routing)
    action_url = models.CharField(max_length=500, blank=True)

    is_read = models.BooleanField(default=False)
    is_email_sent = models.BooleanField(default=False)
    read_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'notifications'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['recipient', 'is_read']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f"{self.notification_type} for {self.recipient.get_full_name()}"

    def mark_as_read(self):
        """Mark notification as read"""
        if not self.is_read:
            self.is_read = True
            from django.utils import timezone
            self.read_at = timezone.now()
            self.save()


class NotificationPreference(models.Model):
    """
    User preferences for notifications
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='notification_preferences')

    # Email preferences
    email_booking_requests = models.BooleanField(default=True)
    email_booking_confirmations = models.BooleanField(default=True)
    email_booking_cancellations = models.BooleanField(default=True)
    email_new_messages = models.BooleanField(default=True)
    email_new_reviews = models.BooleanField(default=True)
    email_event_reminders = models.BooleanField(default=True)
    email_marketing = models.BooleanField(default=False)

    # In-app preferences
    app_booking_requests = models.BooleanField(default=True)
    app_booking_confirmations = models.BooleanField(default=True)
    app_booking_cancellations = models.BooleanField(default=True)
    app_new_messages = models.BooleanField(default=True)
    app_new_reviews = models.BooleanField(default=True)
    app_event_reminders = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'notification_preferences'

    def __str__(self):
        return f"Notification preferences for {self.user.get_full_name()}"
