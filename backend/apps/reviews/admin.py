from django.contrib import admin
from .models import Review, ReviewImage, ReviewHelpful


class ReviewImageInline(admin.TabularInline):
    model = ReviewImage
    extra = 1


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'service', 'customer', 'rating', 'is_verified', 'is_featured', 'is_reported', 'created_at')
    list_filter = ('rating', 'is_verified', 'is_featured', 'is_reported', 'created_at')
    search_fields = ('service__title', 'customer__email', 'title', 'comment')
    readonly_fields = ('helpful_count', 'unhelpful_count', 'created_at', 'updated_at', 'response_date')
    inlines = [ReviewImageInline]

    fieldsets = (
        ('Review Information', {
            'fields': ('service', 'booking', 'customer', 'provider')
        }),
        ('Rating', {
            'fields': ('rating', 'quality_rating', 'communication_rating', 'value_rating', 'professionalism_rating')
        }),
        ('Content', {
            'fields': ('title', 'comment')
        }),
        ('Provider Response', {
            'fields': ('provider_response', 'response_date'),
            'classes': ('collapse',)
        }),
        ('Moderation', {
            'fields': ('is_verified', 'is_featured', 'is_reported', 'report_reason')
        }),
        ('Statistics', {
            'fields': ('helpful_count', 'unhelpful_count'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ReviewImage)
class ReviewImageAdmin(admin.ModelAdmin):
    list_display = ('review', 'caption', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('review__service__title', 'caption')


@admin.register(ReviewHelpful)
class ReviewHelpfulAdmin(admin.ModelAdmin):
    list_display = ('review', 'user', 'vote', 'created_at')
    list_filter = ('vote', 'created_at')
    search_fields = ('review__service__title', 'user__email')
