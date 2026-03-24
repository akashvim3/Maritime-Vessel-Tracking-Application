from django.db import models
from django.contrib.gis.db import models as gis_models
from core.models import TimestampedModel


class Vessel(TimestampedModel):
    """Main Vessel model"""
    # Identifiers
    name = models.CharField(max_length=255, unique=True)
    imo = models.CharField(max_length=20, unique=True, db_index=True)
    mmsi = models.CharField(max_length=20, unique=True, db_index=True)
    call_sign = models.CharField(max_length=20, blank=True)
    
    # Vessel Details
    vessel_type = models.CharField(
        max_length=50,
        choices=[
            ('cargo', 'Cargo Ship'),
            ('tanker', 'Tanker'),
            ('container', 'Container Ship'),
            ('bulk_carrier', 'Bulk Carrier'),
            ('general_cargo', 'General Cargo'),
            ('ro_ro', 'RoRo Vessel'),
            ('reefer', 'Reefer Ship'),
            ('multi_purpose', 'Multi-Purpose'),
            ('yacht', 'Yacht'),
            ('other', 'Other'),
        ]
    )
    flag = models.CharField(max_length=100)  # Country flag
    owner = models.CharField(max_length=255)
    length = models.FloatField(null=True, blank=True)  # Length in meters
    width = models.FloatField(null=True, blank=True)   # Width (beam) in meters
    draft = models.FloatField(null=True, blank=True)   # Draft in meters
    gross_tonnage = models.FloatField(null=True, blank=True)
    deadweight_tonnage = models.FloatField(null=True, blank=True)
    
    # Current Position & Status
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    position = gis_models.PointField(null=True, blank=True, geography=True)
    
    speed = models.FloatField(default=0)  # knots
    course = models.FloatField(null=True, blank=True)  # degrees (0-360)
    heading = models.FloatField(null=True, blank=True)
    
    # Navigation
    destination = models.CharField(max_length=255, blank=True)
    eta = models.DateTimeField(null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ('underway', 'Underway'),
            ('anchored', 'Anchored'),
            ('moored', 'Moored'),
            ('docked', 'Docked'),
            ('aground', 'Aground'),
            ('restricted', 'Restricted'),
            ('unknown', 'Unknown'),
        ],
        default='unknown'
    )
    
    # Operational
    is_active = models.BooleanField(default=True)
    last_position_update = models.DateTimeField(null=True, blank=True)
    data_source = models.CharField(
        max_length=50,
        choices=[
            ('ais', 'AIS'),
            ('manual', 'Manual Input'),
            ('api', 'External API'),
        ],
        default='ais'
    )
    
    class Meta:
        ordering = ['-updated_at']
        indexes = [
            models.Index(fields=['mmsi']),
            models.Index(fields=['imo']),
            models.Index(fields=['is_active']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.mmsi})"
    
    @property
    def coordinates(self):
        """Return tuple of (latitude, longitude)"""
        if self.latitude and self.longitude:
            return (self.latitude, self.longitude)
        return None


class VesselRoute(TimestampedModel):
    """Historical route tracking for vessels"""
    vessel = models.ForeignKey(Vessel, on_delete=models.CASCADE, related_name='routes')
    
    latitude = models.FloatField()
    longitude = models.FloatField()
    position = gis_models.PointField(geography=True)
    
    speed = models.FloatField()
    course = models.FloatField(null=True, blank=True)
    heading = models.FloatField(null=True, blank=True)
    
    timestamp = models.DateTimeField(db_index=True)
    
    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['vessel', 'timestamp']),
        ]
    
    def __str__(self):
        return f"{self.vessel.name} - {self.timestamp}"


class VesselStats(TimestampedModel):
    """Aggregated statistics for vessels"""
    vessel = models.OneToOneField(Vessel, on_delete=models.CASCADE, related_name='stats')
    
    total_distance_traveled = models.FloatField(default=0)  # nautical miles
    avg_speed = models.FloatField(default=0)
    max_speed = models.FloatField(default=0)
    total_voyages = models.IntegerField(default=0)
    
    last_port = models.CharField(max_length=255, blank=True)
    last_port_departure = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"Stats for {self.vessel.name}"

