from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, UserProfile, ServiceProviderProfile
from apps.notifications.models import NotificationPreference


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Create UserProfile and NotificationPreference when a new user is created
    """
    if created:
        UserProfile.objects.create(user=instance)
        NotificationPreference.objects.create(user=instance)

        # Create ServiceProviderProfile if user is a provider
        if instance.user_type == 'provider':
            ServiceProviderProfile.objects.create(
                user=instance,
                business_name=f"{instance.get_full_name()}'s Business",
                business_description="",
                city="",
                country=""
            )


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """
    Save UserProfile when user is saved
    """
    if hasattr(instance, 'profile'):
        instance.profile.save()
