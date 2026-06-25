from django.contrib import admin
from .models import Thread, Message, MessageAttachment, Notification, MessageDraft


@admin.register(Thread)
class ThreadAdmin(admin.ModelAdmin):
    list_display = ['name', 'thread_type', 'created_by', 'created_at', 'updated_at']
    list_filter = ['thread_type', 'created_at']
    search_fields = ['name', 'created_by__email']
    filter_horizontal = ['participants']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['thread', 'sender', 'priority', 'is_read', 'created_at']
    list_filter = ['priority', 'is_read', 'created_at']
    search_fields = ['content', 'sender__email']
    readonly_fields = ['content_encrypted', 'created_at', 'updated_at']
    filter_horizontal = ['read_by']


@admin.register(MessageAttachment)
class MessageAttachmentAdmin(admin.ModelAdmin):
    list_display = ['message', 'file_name', 'file_size', 'file_type', 'is_scanned', 'scan_result']
    list_filter = ['is_scanned', 'scan_result', 'file_type']
    search_fields = ['file_name']
    readonly_fields = ['file_size', 'file_type', 'uploaded_at']


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['recipient', 'notification_type', 'title', 'is_read', 'created_at']
    list_filter = ['notification_type', 'is_read', 'created_at']
    search_fields = ['title', 'message', 'recipient__email']
    readonly_fields = ['created_at']


@admin.register(MessageDraft)
class MessageDraftAdmin(admin.ModelAdmin):
    list_display = ['user', 'thread', 'created_at', 'updated_at']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['content', 'user__email']
    readonly_fields = ['created_at', 'updated_at']
