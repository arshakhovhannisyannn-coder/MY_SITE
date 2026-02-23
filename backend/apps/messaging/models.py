from django.db import models
from apps.users.models import User
from apps.services.models import Service


class Conversation(models.Model):
    """
    Conversation thread between two users
    """
    participants = models.ManyToManyField(User, related_name='conversations')
    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='conversations',
        help_text="Service being discussed (optional)"
    )
    subject = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'conversations'
        ordering = ['-updated_at']

    def __str__(self):
        participant_names = ", ".join([u.get_full_name() for u in self.participants.all()])
        return f"Conversation: {participant_names}"

    def get_other_participant(self, user):
        """Get the other participant in the conversation"""
        return self.participants.exclude(id=user.id).first()

    def get_last_message(self):
        """Get the last message in the conversation"""
        return self.messages.first()

    def mark_as_read(self, user):
        """Mark all messages in conversation as read for a user"""
        self.messages.filter(recipient=user, is_read=False).update(is_read=True)


class Message(models.Model):
    """
    Individual messages within a conversation
    """
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    content = models.TextField()
    is_read = models.BooleanField(default=False)
    read_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'messages'
        ordering = ['-created_at']

    def __str__(self):
        return f"Message from {self.sender.get_full_name()} to {self.recipient.get_full_name()}"


class MessageAttachment(models.Model):
    """
    File attachments for messages
    """
    message = models.ForeignKey(Message, on_delete=models.CASCADE, related_name='attachments')
    file = models.FileField(upload_to='message_attachments/')
    file_name = models.CharField(max_length=255)
    file_size = models.IntegerField(help_text="File size in bytes")
    file_type = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'message_attachments'

    def __str__(self):
        return f"Attachment: {self.file_name}"
