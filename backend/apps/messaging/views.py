from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Q

from .models import Conversation, Message
from .serializers import (
    ConversationListSerializer, ConversationDetailSerializer, MessageCreateSerializer
)


class ConversationListView(generics.ListAPIView):
    """GET /api/messages/conversations/ - List user's conversations"""
    serializer_class = ConversationListSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Conversation.objects.filter(
            participants=self.request.user
        ).prefetch_related('participants', 'messages').order_by('-updated_at')


class ConversationDetailView(generics.RetrieveAPIView):
    """GET /api/messages/conversations/<id>/ - Get conversation with messages"""
    serializer_class = ConversationDetailSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Conversation.objects.filter(participants=self.request.user)

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()

        # Mark messages as read
        instance.mark_as_read(request.user)

        serializer = self.get_serializer(instance)
        return Response(serializer.data)


class MessageCreateView(generics.CreateAPIView):
    """POST /api/messages/ - Send message"""
    serializer_class = MessageCreateSerializer
    permission_classes = [permissions.IsAuthenticated]


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def unread_count(request):
    """GET /api/messages/unread-count/ - Get unread message count"""
    count = Message.objects.filter(
        recipient=request.user,
        is_read=False
    ).count()

    return Response({'unread_count': count})


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_conversation_read(request, conversation_id):
    """POST /api/messages/conversations/<id>/mark-read/"""
    try:
        conversation = Conversation.objects.get(
            id=conversation_id,
            participants=request.user
        )
    except Conversation.DoesNotExist:
        return Response({'error': 'Conversation not found'}, status=status.HTTP_404_NOT_FOUND)

    conversation.mark_as_read(request.user)
    return Response({'message': 'Conversation marked as read'})
