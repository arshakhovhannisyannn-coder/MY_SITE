from rest_framework import serializers
from .models import Conversation, Message, MessageAttachment
from apps.users.serializers import UserSerializer


class MessageSerializer(serializers.ModelSerializer):
    sender = UserSerializer(read_only=True)
    sender_name = serializers.CharField(source='sender.get_full_name', read_only=True)
    recipient_name = serializers.CharField(source='recipient.get_full_name', read_only=True)

    class Meta:
        model = Message
        fields = [
            'id', 'conversation', 'sender', 'sender_name', 'recipient',
            'recipient_name', 'content', 'is_read', 'read_at', 'created_at'
        ]
        read_only_fields = ['id', 'sender', 'is_read', 'read_at', 'created_at']


class ConversationListSerializer(serializers.ModelSerializer):
    """Serializer for listing conversations"""
    participants = UserSerializer(many=True, read_only=True)
    last_message = serializers.SerializerMethodField()
    unread_count = serializers.SerializerMethodField()
    other_participant = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = [
            'id', 'participants', 'other_participant', 'service', 'subject',
            'last_message', 'unread_count', 'created_at', 'updated_at'
        ]

    def get_last_message(self, obj):
        last_message = obj.get_last_message()
        if last_message:
            return {
                'id': last_message.id,
                'content': last_message.content,
                'sender_id': last_message.sender.id,
                'created_at': last_message.created_at
            }
        return None

    def get_unread_count(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.messages.filter(recipient=request.user, is_read=False).count()
        return 0

    def get_other_participant(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            other = obj.get_other_participant(request.user)
            if other:
                return UserSerializer(other).data
        return None


class ConversationDetailSerializer(serializers.ModelSerializer):
    """Serializer for conversation detail view"""
    participants = UserSerializer(many=True, read_only=True)
    messages = MessageSerializer(many=True, read_only=True)
    other_participant = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = [
            'id', 'participants', 'other_participant', 'service', 'subject',
            'messages', 'created_at', 'updated_at'
        ]

    def get_other_participant(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            other = obj.get_other_participant(request.user)
            if other:
                return UserSerializer(other).data
        return None


class MessageCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating messages"""
    conversation_id = serializers.PrimaryKeyRelatedField(
        queryset=Conversation.objects.all(),
        write_only=True,
        source='conversation',
        required=False
    )
    recipient_id = serializers.IntegerField(
        write_only=True,
        required=False
    )
    service_id = serializers.IntegerField(write_only=True, required=False)

    class Meta:
        model = Message
        fields = ['conversation_id', 'recipient_id', 'service_id', 'content']

    def validate_recipient_id(self, value):
        """Validate recipient exists"""
        from apps.users.models import User
        try:
            recipient = User.objects.get(id=value)
            return recipient
        except User.DoesNotExist:
            raise serializers.ValidationError("Recipient not found")

    def validate(self, attrs):
        """Either conversation_id or recipient_id must be provided"""
        if not attrs.get('conversation') and not attrs.get('recipient'):
            raise serializers.ValidationError(
                "Either conversation_id or recipient_id must be provided"
            )
        return attrs

    def create(self, validated_data):
        request = self.context.get('request')
        validated_data['sender'] = request.user

        # Get or create conversation
        conversation = validated_data.pop('conversation', None)

        if not conversation:
            recipient = validated_data['recipient']
            service_id = validated_data.pop('service_id', None)

            # Check if conversation already exists
            from django.db.models import Q
            conversation = Conversation.objects.filter(
                participants=request.user
            ).filter(
                participants=recipient
            ).first()

            if not conversation:
                # Create new conversation
                conversation = Conversation.objects.create(
                    subject=f"Conversation with {recipient.get_full_name()}"
                )
                conversation.participants.add(request.user, recipient)

                if service_id:
                    from apps.services.models import Service
                    try:
                        service = Service.objects.get(id=service_id)
                        conversation.service = service
                        conversation.subject = f"Inquiry about {service.title}"
                        conversation.save()
                    except Service.DoesNotExist:
                        pass

        validated_data['conversation'] = conversation

        # Set recipient if not set
        if 'recipient' not in validated_data:
            validated_data['recipient'] = conversation.get_other_participant(request.user)

        message = Message.objects.create(**validated_data)

        # Update conversation timestamp
        conversation.save()  # This will update the updated_at field

        return message
