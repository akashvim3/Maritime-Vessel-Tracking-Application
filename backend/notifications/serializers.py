from rest_framework import serializers
from .models import Notification, NotificationPreference


class NotificationSerializer(serializers.ModelSerializer):
    alert_title = serializers.CharField(source='alert.title', read_only=True)
    
    class Meta:
        model = Notification
        fields = [
            'id', 'title', 'message', 'notification_type', 'severity',
            'is_read', 'read_at', 'alert', 'alert_title', 'created_at'
        ]


class NotificationPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = NotificationPreference
        fields = [
            'enable_email', 'enable_push', 'enable_in_app',
            'quiet_hours_enabled', 'quiet_hours_start', 'quiet_hours_end',
            'notify_geo_fence', 'notify_eta_delay', 'notify_collision_risk', 'notify_system',
            'min_severity'
        ]

