from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.utils import timezone
from .models import Booking, BookingStatusHistory
from apps.services.models import ServiceAvailability
from apps.notifications.models import Notification


@receiver(pre_save, sender=Booking)
def track_status_change(sender, instance, **kwargs):
    """
    Track status changes and create history record
    """
    if instance.pk:
        try:
            old_instance = Booking.objects.get(pk=instance.pk)
            if old_instance.status != instance.status:
                BookingStatusHistory.objects.create(
                    booking=instance,
                    old_status=old_instance.status,
                    new_status=instance.status,
                    changed_by=None  # Will be set in the view
                )

                # Update timestamps based on status
                if instance.status == 'confirmed' and not instance.confirmed_at:
                    instance.confirmed_at = timezone.now()
                elif instance.status == 'completed' and not instance.completed_at:
                    instance.completed_at = timezone.now()
                elif instance.status == 'cancelled' and not instance.cancelled_at:
                    instance.cancelled_at = timezone.now()
        except Booking.DoesNotExist:
            pass


@receiver(post_save, sender=Booking)
def handle_booking_creation(sender, instance, created, **kwargs):
    """
    Handle actions after booking is created or updated
    """
    if created:
        # Create notification for provider
        Notification.objects.create(
            recipient=instance.provider,
            notification_type='booking_request',
            title='New Booking Request',
            message=f'You have a new booking request from {instance.customer.get_full_name()} for {instance.service.title}',
            action_url=f'/dashboard/bookings/{instance.id}'
        )

        # Update service availability to booked
        ServiceAvailability.objects.update_or_create(
            service=instance.service,
            date=instance.booking_date,
            defaults={'status': 'booked'}
        )
    else:
        # Handle status change notifications
        if instance.status == 'confirmed':
            Notification.objects.create(
                recipient=instance.customer,
                notification_type='booking_confirmed',
                title='Booking Confirmed',
                message=f'Your booking for {instance.service.title} has been confirmed!',
                action_url=f'/dashboard/bookings/{instance.id}'
            )
        elif instance.status == 'declined':
            Notification.objects.create(
                recipient=instance.customer,
                notification_type='booking_declined',
                title='Booking Declined',
                message=f'Your booking request for {instance.service.title} has been declined.',
                action_url=f'/dashboard/bookings/{instance.id}'
            )

            # Free up availability
            ServiceAvailability.objects.filter(
                service=instance.service,
                date=instance.booking_date
            ).update(status='available')
        elif instance.status == 'cancelled':
            # Notify the other party
            recipient = instance.provider if instance.cancelled_by == instance.customer else instance.customer
            Notification.objects.create(
                recipient=recipient,
                notification_type='booking_cancelled',
                title='Booking Cancelled',
                message=f'The booking for {instance.service.title} has been cancelled.',
                action_url=f'/dashboard/bookings/{instance.id}'
            )

            # Free up availability
            ServiceAvailability.objects.filter(
                service=instance.service,
                date=instance.booking_date
            ).update(status='available')
