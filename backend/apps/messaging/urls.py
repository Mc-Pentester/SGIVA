from django.urls import path
from .views import (
    ThreadListCreateView, ThreadDetailView,
    MessageListCreateView, MessageDetailView,
    MessageAttachmentListCreateView,
    NotificationListView, NotificationDetailView,
    MessageDraftListCreateView, MessageDraftDetailView,
    mark_message_read, mark_notification_read, unread_count
)

urlpatterns = [
    path('threads/', ThreadListCreateView.as_view(), name='thread-list'),
    path('threads/<int:pk>/', ThreadDetailView.as_view(), name='thread-detail'),
    path('threads/<int:thread_id>/messages/', MessageListCreateView.as_view(), name='thread-messages'),
    path('messages/', MessageListCreateView.as_view(), name='message-list'),
    path('messages/<int:pk>/', MessageDetailView.as_view(), name='message-detail'),
    path('messages/<int:message_id>/mark-read/', mark_message_read, name='mark-message-read'),
    path('attachments/', MessageAttachmentListCreateView.as_view(), name='attachment-list'),
    path('notifications/', NotificationListView.as_view(), name='notification-list'),
    path('notifications/<int:pk>/', NotificationDetailView.as_view(), name='notification-detail'),
    path('notifications/<int:notification_id>/mark-read/', mark_notification_read, name='mark-notification-read'),
    path('drafts/', MessageDraftListCreateView.as_view(), name='draft-list'),
    path('drafts/<int:pk>/', MessageDraftDetailView.as_view(), name='draft-detail'),
    path('unread-count/', unread_count, name='unread-count'),
]
