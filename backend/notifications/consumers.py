from channels.generic.websocket import AsyncWebsocketConsumer
import json
from asgiref.sync import sync_to_async
from .models import Notification


class NotificationConsumer(AsyncWebsocketConsumer):
    """WebSocket consumer for real-time notifications"""
    
    async def connect(self):
        self.user = self.scope["user"]
        
        if not self.user.is_authenticated:
            await self.close()
            return
        
        self.room_group_name = f'notifications_{self.user.id}'
        
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()
        
        # Send unread count on connect
        unread_count = await self.get_unread_count()
        await self.send(text_data=json.dumps({
            'type': 'notification_count',
            'unread_count': unread_count,
        }))
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
    
    async def receive(self, text_data):
        """Handle incoming messages"""
        try:
            data = json.loads(text_data)
            action = data.get('action')
            
            if action == 'mark_read':
                notification_id = data.get('notification_id')
                await self.mark_notification_read(notification_id)
            
            elif action == 'mark_all_read':
                await self.mark_all_read()
        
        except json.JSONDecodeError:
            await self.send_error("Invalid JSON")
    
    async def notification_created(self, event):
        """Send new notification to user"""
        await self.send(text_data=json.dumps({
            'type': 'notification_created',
            'notification': event['notification'],
        }))
    
    async def notification_count_update(self, event):
        """Update notification count"""
        await self.send(text_data=json.dumps({
            'type': 'notification_count',
            'unread_count': event['unread_count'],
        }))
    
    @sync_to_async
    def get_unread_count(self):
        """Get unread notification count"""
        return Notification.objects.filter(
            user=self.user,
            is_read=False
        ).count()
    
    @sync_to_async
    def mark_notification_read(self, notification_id):
        """Mark notification as read"""
        from django.utils import timezone
        try:
            notification = Notification.objects.get(id=notification_id, user=self.user)
            notification.is_read = True
            notification.read_at = timezone.now()
            notification.save()
        except Notification.DoesNotExist:
            pass
    
    @sync_to_async
    def mark_all_read(self):
        """Mark all notifications as read"""
        from django.utils import timezone
        Notification.objects.filter(
            user=self.user,
            is_read=False
        ).update(is_read=True, read_at=timezone.now())
    
    async def send_error(self, message):
        """Send error message"""
        await self.send(text_data=json.dumps({
            'type': 'error',
            'message': message,
        }))

