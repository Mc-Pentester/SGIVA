from rest_framework import serializers
from .models import Thread, Message, MessageAttachment, Notification, MessageDraft


class ThreadSerializer(serializers.ModelSerializer):
    participants_names = serializers.SerializerMethodField()
    participant_count = serializers.SerializerMethodField()
    last_message = serializers.SerializerMethodField()
    
    class Meta:
        model = Thread
        fields = ['id', 'name', 'thread_type', 'participants', 'participants_names', 
                  'participant_count', 'last_message', 'created_by', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_participants_names(self, obj):
        return ', '.join([p.get_full_name() or p.email for p in obj.participants.all()])
    
    def get_participant_count(self, obj):
        return obj.participants.count()
    
    def get_last_message(self, obj):
        last_msg = obj.messages.last()
        if last_msg:
            return {
                'id': last_msg.id,
                'sender': last_msg.sender.get_full_name() or last_msg.sender.email,
                'content': last_msg.content[:100],
                'created_at': last_msg.created_at
            }
        return None


class MessageAttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = MessageAttachment
        fields = ['id', 'file', 'file_name', 'file_size', 'file_type', 
                  'is_scanned', 'scan_result', 'uploaded_at']
        read_only_fields = ['id', 'file_size', 'file_type', 'is_scanned', 'scan_result', 'uploaded_at']


class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.CharField(source='sender.get_full_name', read_only=True)
    sender_email = serializers.EmailField(source='sender.email', read_only=True)
    attachments = MessageAttachmentSerializer(many=True, read_only=True)
    reply_to_content = serializers.CharField(source='reply_to.content', read_only=True)
    
    class Meta:
        model = Message
        fields = ['id', 'thread', 'sender', 'sender_name', 'sender_email', 
                  'content', 'content_encrypted', 'priority', 'is_read', 
                  'read_by', 'reply_to', 'reply_to_content', 'attachments', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'content_encrypted', 'created_at', 'updated_at']
    
    def to_representation(self, instance):
        data = super().to_representation(instance)
        # Decrypt content for display
        data['content'] = instance.decrypt_content()
        return data


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'recipient', 'notification_type', 'title', 'message', 
                  'thread', 'message_obj', 'is_read', 'created_at']
        read_only_fields = ['id', 'created_at']


class MessageDraftSerializer(serializers.ModelSerializer):
    class Meta:
        model = MessageDraft
        fields = ['id', 'user', 'thread', 'content', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class ThreadCreateSerializer(serializers.ModelSerializer):
    participant_ids = serializers.ListField(write_only=True)
    
    class Meta:
        model = Thread
        fields = ['name', 'thread_type', 'participant_ids', 'created_by']
    
    def create(self, validated_data):
        participant_ids = validated_data.pop('participant_ids')
        thread = Thread.objects.create(**validated_data)
        thread.participants.set(participant_ids)
        return thread


class MessageCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['thread', 'content', 'priority', 'reply_to']
