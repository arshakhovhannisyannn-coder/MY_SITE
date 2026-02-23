from django.contrib import admin
from .models import Notification, NotificationPreference


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'recipient', 'notification_type', 'title', 'is_read', 'is_email_sent', 'created_at')
    list_filter = ('notification_type', 'is_read', 'is_email_sent', 'created_at')
    search_fields = ('recipient__email', 'title', 'message')
    readonly_fields = ('created_at', 'read_at')
    date_hierarchy = 'created_at'

    fieldsets = (
        ('Notification Details', {
            'fields': ('recipient', 'notification_type', 'title', 'message', 'action_url')
        }),
        ('Related Object', {
            'fields': ('content_type', 'object_id'),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('is_read', 'read_at', 'is_email_sent')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(NotificationPreference)
class NotificationPreferenceAdmin(admin.ModelAdmin):
    list_display = ('user', 'email_booking_requests', 'email_new_messages', 'email_new_reviews')
    search_fields = ('user__email', 'user__first_name', 'user__last_name')

    fieldsets = (
        ('Email Notifications', {
            'fields': (
                'email_booking_requests',
                'email_booking_confirmations',
                'email_booking_cancellations',
                'email_new_messages',
                'email_new_reviews',
                'email_event_reminders',
                'email_marketing'
            )
        }),
        ('In-App Notifications', {
            'fields': (
                'app_booking_requests',
                'app_booking_confirmations',
                'app_booking_cancellations',
                'app_new_messages',
                'app_new_reviews',
                'app_event_reminders'
            )
        }),
    )
