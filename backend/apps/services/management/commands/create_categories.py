"""
Management command to create default service categories.

Run with: python manage.py create_categories

These categories are used during provider registration.
Providers must select one category, which determines:
1. Their ServiceProviderProfile.service_category
2. Which category their auto-created Service listing belongs to
3. How they are filtered on the Service Listings page
"""
from django.core.management.base import BaseCommand
from apps.services.models import ServiceCategory
from django.utils.text import slugify


class Command(BaseCommand):
    help = 'Create default service categories for the marketplace'

    def handle(self, *args, **options):
        # Define default categories with icons (emoji or icon class names)
        categories = [
            {'name': 'Singer', 'icon': '🎤', 'description': 'Professional singers and vocalists'},
            {'name': 'DJ', 'icon': '🎵', 'description': 'DJs and music entertainment'},
            {'name': 'Photographer', 'icon': '📷', 'description': 'Photography services'},
            {'name': 'Videographer', 'icon': '🎬', 'description': 'Video recording and production'},
            {'name': 'Event Host', 'icon': '🎭', 'description': 'MCs and event hosts'},
            {'name': 'Musician', 'icon': '🎸', 'description': 'Musicians and bands'},
            {'name': 'Dancer', 'icon': '💃', 'description': 'Dancers and dance groups'},
            {'name': 'Makeup Artist', 'icon': '💄', 'description': 'Makeup and beauty services'},
            {'name': 'Caterer', 'icon': '🍽️', 'description': 'Catering and food services'},
            {'name': 'Decorator', 'icon': '🎨', 'description': 'Event decoration services'},
            {'name': 'Florist', 'icon': '💐', 'description': 'Floral arrangements and design'},
            {'name': 'Transportation', 'icon': '🚗', 'description': 'Transportation services'},
            {'name': 'Fitness Trainer', 'icon': '💪', 'description': 'Personal fitness training'},
            {'name': 'Tutor', 'icon': '📚', 'description': 'Educational tutoring services'},
            {'name': 'Chef', 'icon': '👨‍🍳', 'description': 'Private chef services'},
            {'name': 'Planner', 'icon': '📋', 'description': 'Event planning and coordination'},
            {'name': 'Sound Engineer', 'icon': '🔊', 'description': 'Audio and sound services'},
            {'name': 'Lighting', 'icon': '💡', 'description': 'Lighting design and equipment'},
            {'name': 'Security', 'icon': '🛡️', 'description': 'Security services'},
            {'name': 'Other', 'icon': '📦', 'description': 'Other professional services'},
        ]

        created_count = 0
        updated_count = 0

        for cat_data in categories:
            slug = slugify(cat_data['name'])
            category, created = ServiceCategory.objects.update_or_create(
                slug=slug,
                defaults={
                    'name': cat_data['name'],
                    'icon': cat_data['icon'],
                    'description': cat_data['description'],
                    'is_active': True,
                }
            )
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f"Created: {cat_data['name']}"))
            else:
                updated_count += 1
                self.stdout.write(f"Updated: {cat_data['name']}")

        self.stdout.write(self.style.SUCCESS(
            f"\nDone! Created: {created_count}, Updated: {updated_count}"
        ))
