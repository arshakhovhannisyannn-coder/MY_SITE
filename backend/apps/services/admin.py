from django.contrib import admin
from .models import EventType, ServiceCategory, Service, ServiceImage, ServiceAvailability, Favorite


@admin.register(EventType)
class EventTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


class ServiceImageInline(admin.TabularInline):
    model = ServiceImage
    extra = 1


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'provider', 'category', 'city', 'base_price', 'status', 'average_rating', 'total_reviews', 'created_at')
    list_filter = ('status', 'category', 'pricing_type', 'is_featured', 'city', 'country')
    search_fields = ('title', 'description', 'provider__email', 'provider__first_name', 'provider__last_name')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('views_count', 'average_rating', 'total_reviews', 'total_bookings')
    filter_horizontal = ('event_types',)
    inlines = [ServiceImageInline]

    fieldsets = (
        ('Basic Information', {
            'fields': ('provider', 'category', 'event_types', 'title', 'slug', 'description', 'status', 'is_featured')
        }),
        ('Pricing', {
            'fields': ('pricing_type', 'base_price', 'max_price', 'price_details')
        }),
        ('Location', {
            'fields': ('location', 'city', 'state', 'country', 'service_areas')
        }),
        ('Details', {
            'fields': ('capacity', 'duration', 'features', 'terms_and_conditions', 'cancellation_policy')
        }),
        ('Media', {
            'fields': ('featured_image', 'video_url')
        }),
        ('Statistics', {
            'fields': ('views_count', 'average_rating', 'total_reviews', 'total_bookings'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ServiceImage)
class ServiceImageAdmin(admin.ModelAdmin):
    list_display = ('service', 'caption', 'order', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('service__title', 'caption')


@admin.register(ServiceAvailability)
class ServiceAvailabilityAdmin(admin.ModelAdmin):
    list_display = ('service', 'date', 'status', 'start_time', 'end_time')
    list_filter = ('status', 'date')
    search_fields = ('service__title',)
    date_hierarchy = 'date'


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'service', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__email', 'service__title')
