from django.db import models
from django.contrib.gis.db import models as gis_models
from core.models import TimestampedModel
from vessels.models import Vessel
from django.contrib.auth.models import User


class GeoFence(TimestampedModel):
    """Restricted/monitored geographic areas"""
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    
    # Geospatial data
    center_latitude = models.FloatField()
    center_longitude = models.FloatField()
    radius_nm = models.FloatField()  # radius in nautical miles
    boundary = gis_models.PolygonField(geography=True, null=True, blank=True)
    
    # Settings
    alert_type = models.CharField(
        max_length=20,
        choices=[
            ('restricted', 'Restricted Zone'),
            ('monitored', 'Monitored Area'),
            ('hazard', 'Hazard Zone'),
            ('port', 'Port Area'),
        ]
    )
    severity = models.CharField(
        max_length=10,
        choices=[
            ('low', 'Low'),
            ('medium', 'Medium'),
            ('high', 'High'),
            ('critical', 'Critical'),
        ],
        default='medium'
    )
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Alert(TimestampedModel):
    """Alert events"""
    vessel = models.ForeignKey(Vessel, on_delete=models.CASCADE, related_name='alerts')
    geo_fence = models.ForeignKey(GeoFence, on_delete=models.SET_NULL, null=True, blank=True)
    
    alert_type = models.CharField(
        max_length=50,
        choices=[
            ('geo_fence_entry', 'Geo-Fence Entry'),
            ('geo_fence_exit', 'Geo-Fence Exit'),
            ('speed_exceeded', 'Speed Exceeded'),
            ('course_deviation', 'Course Deviation'),
            ('eta_delay', 'ETA Delay'),
            ('collision_risk', 'Collision Risk'),
            ('anomaly', 'Anomalous Behavior'),
            ('offline', 'Vessel Offline'),
            ('port_arrival', 'Port Arrival'),
            ('manual', 'Manual Alert'),
        ],
        db_index=True
    )
    
    severity = models.CharField(
        max_length=10,
        choices=[
            ('info', 'Info'),
            ('warning', 'Warning'),
            ('critical', 'Critical'),
        ],
        default='warning'
    )
    
    title = models.CharField(max_length=255)
    description = models.TextField()
    
    # Location data
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    location = gis_models.PointField(geography=True, null=True, blank=True)
    
    # Status
    status = models.CharField(
        max_length=20,
        choices=[
            ('active', 'Active'),
            ('acknowledged', 'Acknowledged'),
            ('resolved', 'Resolved'),
            ('dismissed', 'Dismissed'),
        ],
        default='active'
    )
    
    acknowledged_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='acknowledged_alerts')
    acknowledged_at = models.DateTimeField(null=True, blank=True)
    
    # Additional data
    metadata = models.JSONField(default=dict, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['vessel', 'alert_type']),
            models.Index(fields=['status', 'severity']),
        ]
    
    def __str__(self):
        return f"{self.alert_type} - {self.vessel.name}"


class AnomalyLog(TimestampedModel):
    """Log for detected anomalies (AI-based)"""
    vessel = models.ForeignKey(Vessel, on_delete=models.CASCADE, related_name='anomalies')
    
    anomaly_type = models.CharField(
        max_length=50,
        choices=[
            ('unusual_route', 'Unusual Route'),
            ('unusual_speed', 'Unusual Speed'),
            ('signal_loss', 'Signal Loss'),
            ('spoofing_suspected', 'Spoofing Suspected'),
            ('behavior_change', 'Behavior Change'),
        ]
    )
    
    confidence_score = models.FloatField()  # 0-1
    description = models.TextField()
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.anomaly_type} - {self.vessel.name}"

