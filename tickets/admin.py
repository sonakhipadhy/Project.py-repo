from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, UserProfile, Bus, Route, Schedule, Booking, Payment, Ticket, Review, FAQ

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'role', 'phone', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')
    fieldsets = BaseUserAdmin.fieldsets + (
        ('SmartBus Roles & Info', {'fields': ('role', 'phone', 'profile_picture')}),
    )

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'city', 'state', 'emergency_contact')

@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ('bus_number', 'bus_name', 'bus_type', 'capacity', 'operator', 'is_approved', 'is_active')
    list_filter = ('bus_type', 'is_approved', 'is_active', 'operator')
    search_fields = ('bus_number', 'bus_name')

@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('source', 'destination', 'distance_km', 'estimated_duration')
    search_fields = ('source', 'destination')

@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('bus', 'route', 'travel_date', 'departure_time', 'arrival_time', 'fare', 'status')
    list_filter = ('status', 'travel_date', 'route')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('booking_id', 'passenger', 'schedule', 'seat_numbers', 'total_fare', 'status', 'booked_at')
    list_filter = ('status', 'booked_at')
    search_fields = ('booking_id', 'passenger__username', 'seat_numbers')

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'booking', 'passenger', 'amount', 'payment_method', 'status', 'paid_at')
    list_filter = ('payment_method', 'status')
    search_fields = ('transaction_id', 'passenger__username')

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('ticket_number', 'booking', 'generated_at')
    search_fields = ('ticket_number', 'booking__booking_id')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('passenger', 'bus', 'rating', 'created_at')
    list_filter = ('rating',)

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'category')
    list_filter = ('category',)
