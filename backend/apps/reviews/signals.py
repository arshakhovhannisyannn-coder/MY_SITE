from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Review
from apps.notifications.models import Notification


@receiver(post_save, sender=Review)
def handle_review_creation(sender, instance, created, **kwargs):
    """
    Handle actions after review is created or updated
    """
    if created:
        # Update service rating
        instance.service.update_rating()

        # Update provider rating
        if hasattr(instance.provider, 'provider_profile'):
            instance.provider.provider_profile.update_rating()

        # Increment service total bookings
        instance.service.total_bookings += 1
        instance.service.save(update_fields=['total_bookings'])

        # Create notification for provider
        Notification.objects.create(
            recipient=instance.provider,
            notification_type='new_review',
            title='New Review Received',
            message=f'{instance.customer.get_full_name()} left a {instance.rating}-star review for {instance.service.title}',
            action_url=f'/dashboard/reviews/{instance.id}'
        )
    else:
        # If provider responded
        if instance.provider_response and not kwargs.get('update_fields'):
            Notification.objects.create(
                recipient=instance.customer,
                notification_type='review_response',
                title='Provider Responded to Your Review',
                message=f'{instance.provider.get_full_name()} responded to your review of {instance.service.title}',
                action_url=f'/services/{instance.service.slug}'
            )


@receiver(post_delete, sender=Review)
def handle_review_deletion(sender, instance, **kwargs):
    """
    Update ratings after review is deleted
    """
    # Update service rating
    instance.service.update_rating()

    # Update provider rating
    if hasattr(instance.provider, 'provider_profile'):
        instance.provider.provider_profile.update_rating()

    # Decrement service total bookings
    if instance.service.total_bookings > 0:
        instance.service.total_bookings -= 1
        instance.service.save(update_fields=['total_bookings'])
