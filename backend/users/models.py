from django.db import models
from django.contrib.auth.models import User
from core.models import TimestampedModel


class UserProfile(TimestampedModel):
    """Extended user profile"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    
    role = models.CharField(
        max_length=20,
        choices=[
            ('admin', 'Administrator'),
            ('operator', 'Operator'),
            ('viewer', 'Viewer'),
        ],
        default='viewer'
    )
    
    company = models.CharField(max_length=255, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    
    is_verified = models.BooleanField(default=False)
    verification_token = models.CharField(max_length=255, blank=True)
    
    def __str__(self):
        return f"Profile for {self.user.username}"


class UserActivity(TimestampedModel):
    """Log user activity"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    
    action = models.CharField(
        max_length=50,
        choices=[
            ('login', 'Login'),
            ('logout', 'Logout'),
            ('vessel_view', 'Vessel View'),
            ('alert_acknowledge', 'Alert Acknowledge'),
            ('alert_resolve', 'Alert Resolve'),
            ('export_data', 'Export Data'),
            ('map_interaction', 'Map Interaction'),
        ]
    )
    
    description = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.action}"

