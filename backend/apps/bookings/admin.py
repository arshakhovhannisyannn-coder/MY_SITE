from django.contrib import admin
from .models import Event, Booking, BookingStatusHistory


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'event_type', 'event_date', 'city', 'guest_count', 'created_at')
    list_filter = ('event_type', 'event_date', 'city')
    search_fields = ('name', 'user__email', 'location')
    date_hierarchy = 'event_date'


class BookingStatusHistoryInline(admin.TabularInline):
    model = BookingStatusHistory
    extra = 0
    readonly_fields = ('old_status', 'new_status', 'changed_by', 'reason', 'created_at')
    can_delete = False


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'service', 'customer', 'provider', 'booking_date', 'status', 'quoted_price', 'created_at')
    list_filter = ('status', 'booking_date', 'created_at')
    search_fields = ('service__title', 'customer__email', 'provider__email', 'event__name')
    date_hierarchy = 'booking_date'
    readonly_fields = ('created_at', 'updated_at', 'confirmed_at', 'completed_at', 'cancelled_at')
    inlines = [BookingStatusHistoryInline]

    fieldsets = (
        ('Booking Information', {
            'fields': ('event', 'service', 'customer', 'provider', 'status')
        }),
        ('Schedule', {
            'fields': ('booking_date', 'start_time', 'end_time')
        }),
        ('Details', {
            'fields': ('guest_count', 'special_requests', 'customer_notes', 'provider_notes')
        }),
        ('Pricing', {
            'fields': ('quoted_price', 'final_price')
        }),
        ('Cancellation', {
            'fields': ('cancellation_reason', 'cancelled_by', 'cancelled_at'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'confirmed_at', 'completed_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(BookingStatusHistory)
class BookingStatusHistoryAdmin(admin.ModelAdmin):
    list_display = ('booking', 'old_status', 'new_status', 'changed_by', 'created_at')
    list_filter = ('old_status', 'new_status', 'created_at')
    search_fields = ('booking__id', 'booking__service__title')
    date_hierarchy = 'created_at'
    readonly_fields = ('booking', 'old_status', 'new_status', 'changed_by', 'created_at')
