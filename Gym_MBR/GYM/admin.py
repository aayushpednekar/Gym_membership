from django.contrib import admin

from .models import Gym, MembershipType


@admin.register(MembershipType)
class MembershipTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'duration', 'price')
    search_fields = ('name',)


@admin.register(Gym)
class GymAdmin(admin.ModelAdmin):
    list_display = ('name', 'membership_type', 'joined_on', 'city', 'phone')
    list_filter = ('membership_type', 'city')
    search_fields = ('name', 'email', 'phone')
