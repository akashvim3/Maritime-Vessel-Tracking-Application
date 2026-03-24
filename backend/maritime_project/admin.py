from django.contrib import admin
from django.utils.html import format_html
from vessels.models import Vessel, VesselRoute, VesselStats
from alerts.models import Alert, GeoFence, AnomalyLog
from notifications.models import Notification, NotificationPreference
from users.models import UserProfile, UserActivity
from core.models import ChatMessage, APILog


@admin.register(Vessel)
class VesselAdmin(admin.ModelAdmin):
    list_display = ('name', 'mmsi', 'imo', 'vessel_type', 'status', 'speed', 'is_active')
    list_filter = ('vessel_type', 'flag', 'status', 'is_active', 'data_source')
    search_fields = ('name', 'mmsi', 'imo', 'call_sign')
    readonly_fields = ('created_at', 'updated_at', 'last_position_update')
    fieldsets = (
        ('Identity', {
            'fields': ('name', 'mmsi', 'imo', 'call_sign')
        }),
        ('Details', {
            'fields': ('vessel_type', 'flag', 'owner', 'length', 'width', 'draft', 'gross_tonnage', 'deadweight_tonnage')
        }),
        ('Position & Status', {
            'fields': ('latitude', 'longitude', 'position', 'speed', 'course', 'heading', 'status')
        }),
        ('Navigation', {
            'fields': ('destination', 'eta')
        }),
        ('System', {
            'fields': ('is_active', 'data_source', 'last_position_update', 'created_at', 'updated_at')
        }),
    )


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('title', 'vessel', 'alert_type', 'severity', 'status', 'created_at')
    list_filter = ('alert_type', 'severity', 'status', 'created_at')
    search_fields = ('title', 'description', 'vessel__name')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Identification', {
            'fields': ('vessel', 'alert_type', 'geo_fence')
        }),
        ('Details', {
            'fields': ('title', 'description', 'severity', 'metadata')
        }),
        ('Location', {
            'fields': ('latitude', 'longitude', 'location')
        }),
        ('Status', {
            'fields': ('status', 'acknowledged_by', 'acknowledged_at')
        }),
        ('System', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(GeoFence)
class GeoFenceAdmin(admin.ModelAdmin):
    list_display = ('name', 'alert_type', 'severity', 'radius_nm', 'is_active')
    list_filter = ('alert_type', 'severity', 'is_active')
    search_fields = ('name', 'description')


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'notification_type', 'severity', 'is_read', 'created_at')
    list_filter = ('notification_type', 'severity', 'is_read', 'created_at')
    search_fields = ('title', 'message', 'user__username')
    readonly_fields = ('created_at',)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'company', 'is_verified')
    list_filter = ('role', 'is_verified')
    search_fields = ('user__username', 'company')


@admin.register(APILog)
class APILogAdmin(admin.ModelAdmin):
    list_display = ('api_name', 'endpoint', 'status_code', 'response_time', 'created_at')
    list_filter = ('api_name', 'status_code', 'created_at')
    search_fields = ('api_name', 'endpoint')
    readonly_fields = ('created_at',)

