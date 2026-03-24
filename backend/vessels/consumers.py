from channels.generic.websocket import AsyncWebsocketConsumer
import json
from asgiref.sync import sync_to_async
from vessels.models import Vessel


class VesselUpdateConsumer(AsyncWebsocketConsumer):
    """WebSocket consumer for real-time vessel updates"""
    
    async def connect(self):
        self.user = self.scope["user"]
        
        if not self.user.is_authenticated:
            await self.close()
            return
        
        self.room_group_name = 'vessel_updates'
        
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
    
    async def receive(self, text_data):
        """Handle incoming WebSocket messages"""
        try:
            data = json.loads(text_data)
            action = data.get('action')
            
            if action == 'subscribe_vessel':
                vessel_id = data.get('vessel_id')
                await self.subscribe_to_vessel(vessel_id)
            
            elif action == 'unsubscribe_vessel':
                vessel_id = data.get('vessel_id')
                await self.unsubscribe_from_vessel(vessel_id)
        
        except json.JSONDecodeError:
            await self.send_error("Invalid JSON")
    
    async def vessel_update(self, event):
        """Send vessel update to WebSocket"""
        await self.send(text_data=json.dumps({
            'type': 'vessel_update',
            'data': event['data'],
        }))
    
    async def subscribe_to_vessel(self, vessel_id):
        """Subscribe to specific vessel updates"""
        group_name = f'vessel_{vessel_id}'
        await self.channel_layer.group_add(group_name, self.channel_name)
        
        # Send confirmation
        await self.send(text_data=json.dumps({
            'type': 'subscription_confirmed',
            'vessel_id': vessel_id,
        }))
    
    async def unsubscribe_from_vessel(self, vessel_id):
        """Unsubscribe from specific vessel updates"""
        group_name = f'vessel_{vessel_id}'
        await self.channel_layer.group_discard(group_name, self.channel_name)
    
    async def send_error(self, message):
        """Send error message"""
        await self.send(text_data=json.dumps({
            'type': 'error',
            'message': message,
        }))

