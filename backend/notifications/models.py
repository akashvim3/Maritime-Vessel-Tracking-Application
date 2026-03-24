from django.db import models
from django.contrib.auth.models import User
from core.models import TimestampedModel


class Notification(TimestampedModel):
    """Notification system"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications', null=True, blank=True)
    
    title = models.CharField(max_length=255)
    message = models.TextField()
    
    notification_type = models.CharField(
        max_length=50,
        choices=[
            ('geo_fence_entry', 'Geo-Fence Entry'),
            ('geo_fence_exit', 'Geo-Fence Exit'),
            ('eta_delay', 'ETA Delay'),
            ('collision_risk', 'Collision Risk'),
            ('speed_exceeded', 'Speed Exceeded'),
            ('offline', 'Vessel Offline'),
            ('system', 'System'),
            ('alert', 'General Alert'),
        ],
        default='alert'
    )
    
    severity = models.CharField(
        max_length=10,
        choices=[
            ('info', 'Info'),
            ('warning', 'Warning'),
            ('critical', 'Critical'),
        ],
        default='info'
    )
    
    # Status
    is_read = models.BooleanField(default=False)
    read_at = models.DateTimeField(null=True, blank=True)
    
    # Links
    alert = models.ForeignKey('alerts.Alert', on_delete=models.CASCADE, null=True, blank=True, related_name='notifications')
    
    # Delivery channels
    sent_email = models.BooleanField(default=False)
    sent_push = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'is_read']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        user_str = self.user.username if self.user else 'System'
        return f"{user_str} - {self.title}"


class NotificationPreference(models.Model):
    """User notification preferences"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='notification_preferences')
    
    # Enable/disable notifications
    enable_email = models.BooleanField(default=True)
    enable_push = models.BooleanField(default=True)
    enable_in_app = models.BooleanField(default=True)
    
    # Quiet hours
    quiet_hours_enabled = models.BooleanField(default=False)
    quiet_hours_start = models.TimeField(null=True, blank=True)
    quiet_hours_end = models.TimeField(null=True, blank=True)
    
    # Notification types to receive
    notify_geo_fence = models.BooleanField(default=True)
    notify_eta_delay = models.BooleanField(default=True)
    notify_collision_risk = models.BooleanField(default=True)
    notify_system = models.BooleanField(default=True)
    
    # Severity levels to notify
    min_severity = models.CharField(
        max_length=10,
        choices=[
            ('info', 'Info'),
            ('warning', 'Warning'),
            ('critical', 'Critical'),
        ],
        default='info'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Preferences for {self.user.username}"

