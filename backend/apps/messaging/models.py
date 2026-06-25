from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _
from cryptography.fernet import Fernet
import os


class Thread(models.Model):
    THREAD_TYPES = [
        ('direct', _('Direct Message')),
        ('group', _('Group Chat')),
        ('service', _('Service Channel')),
        ('project', _('Project Channel')),
    ]
    
    name = models.CharField(max_length=200, blank=True)
    thread_type = models.CharField(max_length=20, choices=THREAD_TYPES, default='direct')
    participants = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='threads')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='created_threads')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'messaging_threads'
        verbose_name = _('Thread')
        verbose_name_plural = _('Threads')
        ordering = ['-updated_at']
    
    def __str__(self):
        if self.thread_type == 'direct':
            participants_names = ', '.join([p.get_full_name() or p.email for p in self.participants.all()[:2]])
            return f"Direct: {participants_names}"
        return self.name or f"{self.get_thread_type_display()}"


class Message(models.Model):
    PRIORITY_CHOICES = [
        ('normal', _('Normal')),
        ('urgent', _('Urgent')),
        ('critical', _('Critical')),
    ]
    
    thread = models.ForeignKey(Thread, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='sent_messages')
    content = models.TextField()
    content_encrypted = models.TextField(blank=True)  # Encrypted version
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='normal')
    is_read = models.BooleanField(default=False)
    read_by = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='read_messages', blank=True)
    reply_to = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='replies')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'messaging_messages'
        verbose_name = _('Message')
        verbose_name_plural = _('Messages')
        ordering = ['created_at']
    
    def __str__(self):
        return f"{self.sender.email} - {self.content[:50]}"
    
    def save(self, *args, **kwargs):
        # Encrypt the message content
        if self.content:
            encryption_key = os.environ.get('MESSAGE_ENCRYPTION_KEY', Fernet.generate_key())
            if isinstance(encryption_key, str):
                encryption_key = encryption_key.encode()
            fernet = Fernet(encryption_key)
            self.content_encrypted = fernet.encrypt(self.content.encode()).decode()
        super().save(*args, **kwargs)
    
    def decrypt_content(self):
        """Decrypt the message content"""
        if self.content_encrypted:
            encryption_key = os.environ.get('MESSAGE_ENCRYPTION_KEY')
            if encryption_key:
                if isinstance(encryption_key, str):
                    encryption_key = encryption_key.encode()
                fernet = Fernet(encryption_key)
                return fernet.decrypt(self.content_encrypted.encode()).decode()
        return self.content


class MessageAttachment(models.Model):
    message = models.ForeignKey(Message, on_delete=models.CASCADE, related_name='attachments')
    file = models.FileField(upload_to='message_attachments/')
    file_name = models.CharField(max_length=255)
    file_size = models.PositiveIntegerField()
    file_type = models.CharField(max_length=100)
    is_scanned = models.BooleanField(default=False)
    scan_result = models.CharField(max_length=50, blank=True)  # 'clean', 'infected', 'error'
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'messaging_attachments'
        verbose_name = _('Message Attachment')
        verbose_name_plural = _('Message Attachments')
    
    def __str__(self):
        return f"{self.file_name} - {self.message}"
    
    def save(self, *args, **kwargs):
        if self.file:
            self.file_size = self.file.size
            self.file_name = self.file.name
            self.file_type = self.file.name.split('.')[-1].lower() if '.' in self.file.name else ''
        super().save(*args, **kwargs)


class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ('message', _('New Message')),
        ('mention', _('Mention')),
        ('reply', _('Reply')),
        ('system', _('System')),
    ]
    
    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=200)
    message = models.TextField()
    thread = models.ForeignKey(Thread, on_delete=models.SET_NULL, null=True, blank=True, related_name='notifications')
    message_obj = models.ForeignKey(Message, on_delete=models.SET_NULL, null=True, blank=True, related_name='notifications')
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'messaging_notifications'
        verbose_name = _('Notification')
        verbose_name_plural = _('Notifications')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.recipient.email} - {self.title}"


class MessageDraft(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='drafts')
    thread = models.ForeignKey(Thread, on_delete=models.SET_NULL, null=True, blank=True, related_name='drafts')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'messaging_drafts'
        verbose_name = _('Message Draft')
        verbose_name_plural = _('Message Drafts')
        ordering = ['-updated_at']
    
    def __str__(self):
        return f"Draft by {self.user.email}"
