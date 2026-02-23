from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.users.models import User


class EventType(models.Model):
    """
    Types of events (Weddings, Birthdays, etc.)
    """
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True, help_text="Icon class or name")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'event_types'
        ordering = ['name']

    def __str__(self):
        return self.name


class ServiceCategory(models.Model):
    """
    Categories of services (Venues, Catering, Photography, etc.)
    """
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True)
    image = models.ImageField(upload_to='category_images/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'service_categories'
        ordering = ['name']
        verbose_name_plural = 'Service Categories'

    def __str__(self):
        return self.name


class Service(models.Model):
    """
    Services offered by service providers
    """
    PRICING_TYPE_CHOICES = (
        ('hourly', 'Hourly Rate'),
        ('daily', 'Daily Rate'),
        ('package', 'Package Price'),
        ('custom', 'Custom Quote'),
    )

    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('inactive', 'Inactive'),
    )

    provider = models.ForeignKey(User, on_delete=models.CASCADE, related_name='services')
    category = models.ForeignKey(ServiceCategory, on_delete=models.PROTECT, related_name='services')
    event_types = models.ManyToManyField(EventType, related_name='services')

    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    description = models.TextField()

    pricing_type = models.CharField(max_length=10, choices=PRICING_TYPE_CHOICES, default='package')
    base_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    max_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    price_details = models.TextField(blank=True, help_text="Additional pricing information")

    location = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100)
    service_areas = models.TextField(help_text="Comma-separated list of service coverage areas")

    capacity = models.IntegerField(blank=True, null=True, help_text="Maximum capacity (guests, attendees, etc.)")
    duration = models.CharField(max_length=100, blank=True, help_text="Typical service duration")

    features = models.TextField(blank=True, help_text="Key features, comma-separated or JSON")
    terms_and_conditions = models.TextField(blank=True)
    cancellation_policy = models.TextField(blank=True)

    featured_image = models.ImageField(upload_to='services/', blank=True, null=True)
    video_url = models.URLField(blank=True)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='published')
    is_public = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    views_count = models.IntegerField(default=0)
    average_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    total_reviews = models.IntegerField(default=0)
    total_bookings = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'services'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['category', 'status']),
            models.Index(fields=['city', 'status']),
            models.Index(fields=['average_rating']),
        ]

    def __str__(self):
        return self.title

    def increment_views(self):
        """Increment view count"""
        self.views_count += 1
        self.save(update_fields=['views_count'])

    def update_rating(self):
        """Update average rating based on reviews"""
        from apps.reviews.models import Review
        reviews = Review.objects.filter(service=self)
        if reviews.exists():
            self.average_rating = reviews.aggregate(models.Avg('rating'))['rating__avg']
            self.total_reviews = reviews.count()
            self.save(update_fields=['average_rating', 'total_reviews'])


class ServiceImage(models.Model):
    """
    Image gallery for services
    """
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='service_gallery/')
    caption = models.CharField(max_length=255, blank=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'service_images'
        ordering = ['order', 'created_at']

    def __str__(self):
        return f"Image for {self.service.title}"


class ServiceAvailability(models.Model):
    """
    Availability calendar for services
    """
    AVAILABILITY_STATUS = (
        ('available', 'Available'),
        ('booked', 'Booked'),
        ('blocked', 'Blocked'),
    )

    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='availability')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=AVAILABILITY_STATUS, default='available')
    start_time = models.TimeField(blank=True, null=True)
    end_time = models.TimeField(blank=True, null=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'service_availability'
        unique_together = ['service', 'date']
        ordering = ['date']

    def __str__(self):
        return f"{self.service.title} - {self.date} ({self.status})"


class Favorite(models.Model):
    """
    User favorites/wishlist
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'favorites'
        unique_together = ['user', 'service']
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.email} favorited {self.service.title}"
