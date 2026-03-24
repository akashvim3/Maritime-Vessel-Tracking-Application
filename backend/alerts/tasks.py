from celery import shared_task
from django.utils import timezone
from django.contrib.gis.measure import D
from django.contrib.gis.db.models.functions import Distance
import logging

from vessels.models import Vessel
from .models import Alert, GeoFence, AnomalyLog
from notifications.models import Notification

logger = logging.getLogger(__name__)


@shared_task
def check_geo_fences():
    """Check if vessels are in restricted geo-fences"""
    active_vessels = Vessel.objects.filter(is_active=True, latitude__isnull=False, longitude__isnull=False)
    active_geo_fences = GeoFence.objects.filter(is_active=True)
    
    for geo_fence in active_geo_fences:
        for vessel in active_vessels:
            # Simple distance calculation (in production, use PostGIS)
            from math import radians, cos, sin, asin, sqrt
            
            lon1, lat1, lon2, lat2 = map(radians, [
                vessel.longitude, vessel.latitude,
                geo_fence.center_longitude, geo_fence.center_latitude
            ])
            
            dlon = lon2 - lon1
            dlat = lat2 - lat1
            a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
            c = 2 * asin(sqrt(a))
            r = 3440.065  # Radius of earth in nautical miles
            distance_nm = c * r
            
            is_inside = distance_nm <= geo_fence.radius_nm
            
            # Check if we need to create an alert
            recent_alert = Alert.objects.filter(
                vessel=vessel,
                geo_fence=geo_fence,
                created_at__gte=timezone.now() - timezone.timedelta(minutes=30)
            ).exists()
            
            if is_inside and not recent_alert:
                alert = Alert.objects.create(
                    vessel=vessel,
                    geo_fence=geo_fence,
                    alert_type='geo_fence_entry',
                    severity=geo_fence.severity,
                    title=f"{vessel.name} Entering {geo_fence.name}",
                    description=f"Vessel {vessel.name} ({vessel.mmsi}) has entered {geo_fence.name}",
                    latitude=vessel.latitude,
                    longitude=vessel.longitude,
                )
                
                # Create notification
                Notification.objects.create(
                    user=None,  # System notification
                    alert=alert,
                    title=f"Geo-Fence Alert: {vessel.name}",
                    message=f"{vessel.name} entered {geo_fence.name}",
                    notification_type='geo_fence_entry',
                    severity='critical' if geo_fence.severity == 'critical' else 'warning'
                )


@shared_task
def detect_anomalies():
    """Detect anomalous vessel behavior"""
    active_vessels = Vessel.objects.filter(is_active=True)
    
    for vessel in active_vessels:
        # Check for signal loss
        last_update = vessel.last_position_update
        if last_update:
            time_since_update = timezone.now() - last_update
            if time_since_update.total_seconds() > 3600:  # 1 hour
                
                recent_anomaly = AnomalyLog.objects.filter(
                    vessel=vessel,
                    anomaly_type='signal_loss',
                    created_at__gte=timezone.now() - timezone.timedelta(hours=1)
                ).exists()
                
                if not recent_anomaly:
                    AnomalyLog.objects.create(
                        vessel=vessel,
                        anomaly_type='signal_loss',
                        confidence_score=0.95,
                        description=f"No signal from {vessel.name} for {time_since_update.total_seconds()/3600:.1f} hours"
                    )
        
        # Check for unusual speed
        if vessel.speed > 30:  # Typical max speed is ~25 knots for most ships
            recent_anomaly = AnomalyLog.objects.filter(
                vessel=vessel,
                anomaly_type='unusual_speed',
                created_at__gte=timezone.now() - timezone.timedelta(minutes=30)
            ).exists()
            
            if not recent_anomaly:
                AnomalyLog.objects.create(
                    vessel=vessel,
                    anomaly_type='unusual_speed',
                    confidence_score=0.75,
                    description=f"Unusual speed detected: {vessel.speed} knots"
                )


@shared_task
def check_eta_delays():
    """Check for vessels delayed from ETA"""
    vessels_with_eta = Vessel.objects.filter(eta__isnull=False, is_active=True)
    
    for vessel in vessels_with_eta:
        if vessel.eta < timezone.now():
            recent_alert = Alert.objects.filter(
                vessel=vessel,
                alert_type='eta_delay',
                created_at__gte=timezone.now() - timezone.timedelta(hours=1)
            ).exists()
            
            if not recent_alert:
                alert = Alert.objects.create(
                    vessel=vessel,
                    alert_type='eta_delay',
                    severity='warning',
                    title=f"ETA Delay: {vessel.name}",
                    description=f"Vessel {vessel.name} has not arrived by ETA: {vessel.eta}",
                    latitude=vessel.latitude,
                    longitude=vessel.longitude,
                )
                
                Notification.objects.create(
                    alert=alert,
                    title=f"ETA Delay: {vessel.name}",
                    message=f"{vessel.name} is delayed from ETA",
                    notification_type='eta_delay',
                    severity='warning'
                )

