from django.urls import path
from .views import (
    ConversationListView, ConversationDetailView, MessageCreateView,
    unread_count, mark_conversation_read
)

urlpatterns = [
    path('conversations/', ConversationListView.as_view(), name='conversation_list'),
    path('conversations/<int:pk>/', ConversationDetailView.as_view(), name='conversation_detail'),
    path('conversations/<int:conversation_id>/mark-read/', mark_conversation_read, name='mark_conversation_read'),
    path('', MessageCreateView.as_view(), name='message_create'),
    path('unread-count/', unread_count, name='unread_count'),
]
