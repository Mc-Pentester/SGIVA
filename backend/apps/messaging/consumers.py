import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model
from .models import Thread, Message, Notification

User = get_user_model()


class MessageConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = self.scope["user"]
        
        if self.user.is_anonymous:
            await self.close()
            return
        
        # Join user-specific channel
        self.user_channel_name = f'user_{self.user.id}'
        await self.channel_layer.group_add(self.user_channel_name, self.channel_name)
        
        await self.accept()
    
    async def disconnect(self, close_code):
        # Leave user channel
        await self.channel_layer.group_discard(self.user_channel_name, self.channel_name)
    
    async def receive(self, text_data):
        """Receive message from client"""
        try:
            data = json.loads(text_data)
            
            if data.get('type') == 'typing':
                # Broadcast typing status
                thread_id = data.get('thread_id')
                if thread_id:
                    await self.broadcast_typing(thread_id)
            
        except json.JSONDecodeError:
            pass
    
    async def broadcast_typing(self, thread_id):
        """Broadcast typing indicator to thread participants"""
        try:
            thread = await database_sync_to_async(Thread.objects.get)(id=thread_id)
            
            for participant in thread.participants.all():
                if participant.id != self.user.id:
                    channel_name = f'user_{participant.id}'
                    await self.channel_layer.group_send(
                        channel_name,
                        {
                            'type': 'typing_indicator',
                            'user': self.user.get_full_name() or self.user.email,
                            'thread_id': thread_id
                        }
                    )
        except Thread.DoesNotExist:
            pass
    
    async def new_message(self, event):
        """Send new message to client"""
        await self.send(text_data=json.dumps({
            'type': 'new_message',
            'message': event['message']
        }))
    
    async def typing_indicator(self, event):
        """Send typing indicator to client"""
        await self.send(text_data=json.dumps({
            'type': 'typing',
            'user': event['user'],
            'thread_id': event['thread_id']
        }))
    
    async def notification(self, event):
        """Send notification to client"""
        await self.send(text_data=json.dumps({
            'type': 'notification',
            'notification': event['notification']
        }))
