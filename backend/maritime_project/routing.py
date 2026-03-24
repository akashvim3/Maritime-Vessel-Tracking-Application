"""
WebSocket routing for maritime_project
"""

from django.urls import re_path
from vessels.consumers import VesselUpdateConsumer
from notifications.consumers import NotificationConsumer
from core.consumers import ChatConsumer

websocket_urlpatterns = [
    re_path(r'ws/vessels/updates/$', VesselUpdateConsumer.as_asgi()),
    re_path(r'ws/notifications/$', NotificationConsumer.as_asgi()),
    re_path(r'ws/chat/$', ChatConsumer.as_asgi()),
]

