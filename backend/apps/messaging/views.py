from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db.models import Q
from .models import Thread, Message, MessageAttachment, Notification, MessageDraft
from .serializers import (
    ThreadSerializer, ThreadCreateSerializer, MessageSerializer, MessageCreateSerializer,
    MessageAttachmentSerializer, NotificationSerializer, MessageDraftSerializer
)


class ThreadListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ThreadCreateSerializer
        return ThreadSerializer
    
    def get_queryset(self):
        user = self.request.user
        return Thread.objects.filter(participants=user).prefetch_related('participants', 'messages')
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Add the creator to participants
        participant_ids = serializer.validated_data.get('participant_ids', [])
        if request.user.id not in participant_ids:
            participant_ids.append(request.user.id)
        
        thread = Thread.objects.create(
            name=serializer.validated_data.get('name', ''),
            thread_type=serializer.validated_data.get('thread_type', 'direct'),
            created_by=request.user
        )
        thread.participants.set(participant_ids)
        
        # Create notification for other participants
        for participant_id in participant_ids:
            if participant_id != request.user.id:
                Notification.objects.create(
                    recipient_id=participant_id,
                    notification_type='message',
                    title=_('New Conversation'),
                    message=_('You have been added to a new conversation'),
                    thread=thread
                )
        
        return Response(ThreadSerializer(thread).data, status=status.HTTP_201_CREATED)


class ThreadDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ThreadSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        return Thread.objects.filter(participants=user).prefetch_related('participants', 'messages')


class MessageListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return MessageCreateSerializer
        return MessageSerializer
    
    def get_queryset(self):
        user = self.request.user
        thread_id = self.kwargs.get('thread_id')
        
        # Only show messages from threads the user is part of
        if thread_id:
            if Thread.objects.filter(id=thread_id, participants=user).exists():
                return Message.objects.filter(thread_id=thread_id).select_related('sender', 'reply_to').prefetch_related('attachments')
            return Message.objects.none()
        
        # Show all messages from user's threads
        user_threads = Thread.objects.filter(participants=user)
        return Message.objects.filter(thread__in=user_threads).select_related('sender', 'reply_to').prefetch_related('attachments')
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        thread_id = serializer.validated_data['thread'].id if hasattr(serializer.validated_data['thread'], 'id') else serializer.validated_data['thread']
        
        # Verify user is part of the thread
        if not Thread.objects.filter(id=thread_id, participants=request.user).exists():
            return Response(
                {'error': 'You are not a participant in this thread'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        message = Message.objects.create(
            thread_id=thread_id,
            sender=request.user,
            content=serializer.validated_data['content'],
            priority=serializer.validated_data.get('priority', 'normal'),
            reply_to=serializer.validated_data.get('reply_to')
        )
        
        # Create notifications for other participants
        thread = Thread.objects.get(id=thread_id)
        for participant in thread.participants.all():
            if participant != request.user:
                Notification.objects.create(
                    recipient=participant,
                    notification_type='message',
                    title=_('New Message'),
                    message=message.content[:100],
                    thread=thread,
                    message_obj=message
                )
        
        return Response(MessageSerializer(message).data, status=status.HTTP_201_CREATED)


class MessageDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        user_threads = Thread.objects.filter(participants=user)
        return Message.objects.filter(thread__in=user_threads).select_related('sender', 'reply_to')
    
    def update(self, request, *args, **kwargs):
        message = self.get_object()
        
        # Only sender can update their own messages
        if message.sender != request.user:
            return Response(
                {'error': 'You can only edit your own messages'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        return super().update(request, *args, **kwargs)


class MessageAttachmentListCreateView(generics.ListCreateAPIView):
    queryset = MessageAttachment.objects.all()
    serializer_class = MessageAttachmentSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['message', 'is_scanned', 'scan_result']


class NotificationListView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['notification_type', 'is_read']
    ordering = ['-created_at']
    
    def get_queryset(self):
        return Notification.objects.filter(recipient=self.request.user).select_related('thread', 'message_obj')


class NotificationDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Notification.objects.filter(recipient=self.request.user)


class MessageDraftListCreateView(generics.ListCreateAPIView):
    serializer_class = MessageDraftSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return MessageDraft.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class MessageDraftDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MessageDraftSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return MessageDraft.objects.filter(user=self.request.user)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_message_read(request, message_id):
    """Mark a message as read"""
    try:
        message = Message.objects.get(id=message_id)
        thread = message.thread
        
        # Verify user is part of the thread
        if not thread.participants.filter(id=request.user.id).exists():
            return Response(
                {'error': 'You are not a participant in this thread'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        message.read_by.add(request.user)
        if message.sender != request.user:
            message.is_read = True
            message.save()
        
        return Response({'message': 'Message marked as read'})
    except Message.DoesNotExist:
        return Response({'error': 'Message not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_notification_read(request, notification_id):
    """Mark a notification as read"""
    try:
        notification = Notification.objects.get(id=notification_id, recipient=request.user)
        notification.is_read = True
        notification.save()
        return Response({'message': 'Notification marked as read'})
    except Notification.DoesNotExist:
        return Response({'error': 'Notification not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def unread_count(request):
    """Get count of unread messages and notifications"""
    user = request.user
    
    # Count unread messages in user's threads
    user_threads = Thread.objects.filter(participants=user)
    unread_messages = Message.objects.filter(
        thread__in=user_threads
    ).exclude(
        Q(read_by=user) | Q(sender=user)
    ).count()
    
    # Count unread notifications
    unread_notifications = Notification.objects.filter(
        recipient=user,
        is_read=False
    ).count()
    
    return Response({
        'unread_messages': unread_messages,
        'unread_notifications': unread_notifications
    })
