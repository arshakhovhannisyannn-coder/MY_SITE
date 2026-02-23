from rest_framework import serializers
from .models import Notification, NotificationPreference


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = [
            'id', 'notification_type', 'title', 'message', 'action_url',
            'is_read', 'read_at', 'created_at'
        ]
        read_only_fields = ['id', 'created_at', 'read_at']


class NotificationPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = NotificationPreference
        fields = [
            'email_booking_requests', 'email_booking_confirmations',
            'email_booking_cancellations', 'email_new_messages',
            'email_new_reviews', 'email_event_reminders', 'email_marketing',
            'app_booking_requests', 'app_booking_confirmations',
            'app_booking_cancellations', 'app_new_messages',
            'app_new_reviews', 'app_event_reminders'
        ]
