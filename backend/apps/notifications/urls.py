from django.urls import path
from .views import (
    NotificationListView, unread_notifications_count, mark_notification_read,
    mark_all_read, NotificationPreferenceView
)

urlpatterns = [
    path('', NotificationListView.as_view(), name='notification_list'),
    path('unread-count/', unread_notifications_count, name='unread_count'),
    path('<int:notification_id>/mark-read/', mark_notification_read, name='mark_read'),
    path('mark-all-read/', mark_all_read, name='mark_all_read'),
    path('preferences/', NotificationPreferenceView.as_view(), name='preferences'),
]
