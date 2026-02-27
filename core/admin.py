from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, ServiceCategory, ProfessionalProfile, Booking, Review

admin.site.register(User, UserAdmin)
admin.site.register(ServiceCategory)

@admin.register(ProfessionalProfile)
class ProfessionalProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'service_category', 'hourly_rate', 'is_verified')
    list_filter = ('is_verified', 'service_category')
    search_fields = ('user__username', 'bio')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'professional', 'date_requested', 'status', 'created_at')
    list_filter = ('status', 'date_requested')
    search_fields = ('user__username', 'professional__user__username')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('booking', 'rating', 'created_at')
    list_filter = ('rating',)
    search_fields = ('comment',)
