from celery import shared_task
from django.utils import timezone
from datetime import timedelta
import requests
from decouple import config
import logging

from .models import Vessel, VesselRoute
from core.models import APILog

logger = logging.getLogger(__name__)


@shared_task
def fetch_vessel_data():
    """Fetch vessel data from AIS API"""
    api_key = config('MARINELABS_API_KEY', default='')
    
    if not api_key:
        logger.warning("MARINELABS_API_KEY not configured")
        return
    
    try:
        # This is a placeholder - integrate with actual AIS API
        # Example: MarineTraffic API, AISStream, etc.
        response = requests.get(
            'https://api.example.com/vessels',
            headers={'Authorization': f'Bearer {api_key}'},
            timeout=10
        )
        
        APILog.objects.create(
            api_name='MarineTraffic',
            endpoint='/vessels',
            method='GET',
            status_code=response.status_code,
            response_time=response.elapsed.total_seconds() * 1000
        )
        
        if response.status_code == 200:
            vessels_data = response.json()
            
            for vessel_data in vessels_data:
                Vessel.objects.update_or_create(
                    mmsi=vessel_data.get('mmsi'),
                    defaults={
                        'name': vessel_data.get('name'),
                        'imo': vessel_data.get('imo'),
                        'vessel_type': vessel_data.get('type', 'other'),
                        'flag': vessel_data.get('flag'),
                        'latitude': vessel_data.get('latitude'),
                        'longitude': vessel_data.get('longitude'),
                        'speed': vessel_data.get('speed', 0),
                        'course': vessel_data.get('course'),
                        'heading': vessel_data.get('heading'),
                        'destination': vessel_data.get('destination'),
                        'status': vessel_data.get('status', 'unknown'),
                        'last_position_update': timezone.now(),
                    }
                )
        
    except Exception as e:
        logger.error(f"Error fetching vessel data: {str(e)}")
        APILog.objects.create(
            api_name='MarineTraffic',
            endpoint='/vessels',
            method='GET',
            status_code=None,
            error_message=str(e)
        )


@shared_task
def predict_eta():
    """Predict ETA for vessels"""
    vessels = Vessel.objects.filter(
        is_active=True,
        destination__isnull=False
    )
    
    for vessel in vessels:
        try:
            # Placeholder for ETA prediction logic
            # In real implementation, use ML model or distance/speed calculation
            if vessel.speed > 0:
                # Simple calculation: remaining_distance / speed
                # In production, use more sophisticated algorithms
                pass
            
        except Exception as e:
            logger.error(f"Error predicting ETA for {vessel.name}: {str(e)}")


@shared_task
def cleanup_old_routes():
    """Clean up old route data (older than 30 days)"""
    cutoff_date = timezone.now() - timedelta(days=30)
    deleted_count, _ = VesselRoute.objects.filter(timestamp__lt=cutoff_date).delete()
    logger.info(f"Deleted {deleted_count} old route records")

