from django.db import models
from django.contrib.auth.models import User


class TimestampedModel(models.Model):
    """Base model with timestamp fields"""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class ChatMessage(TimestampedModel):
    """Chatbot conversation messages"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_messages')
    message = models.TextField()
    response = models.TextField(blank=True)
    message_type = models.CharField(
        max_length=20,
        choices=[
            ('vessel_search', 'Vessel Search'),
            ('route_info', 'Route Information'),
            ('eta_prediction', 'ETA Prediction'),
            ('alert_query', 'Alert Query'),
            ('general', 'General'),
        ],
        default='general'
    )
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Chat from {self.user.username} - {self.created_at}"


class APILog(TimestampedModel):
    """Log external API calls"""
    api_name = models.CharField(max_length=100)
    endpoint = models.CharField(max_length=500)
    method = models.CharField(max_length=10, default='GET')
    status_code = models.IntegerField(null=True, blank=True)
    request_data = models.JSONField(null=True, blank=True)
    response_data = models.JSONField(null=True, blank=True)
    error_message = models.TextField(blank=True)
    response_time = models.FloatField(null=True, blank=True)  # in milliseconds
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.api_name} - {self.endpoint}"

