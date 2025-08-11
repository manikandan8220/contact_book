from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings

class Contact(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

# ✅ Email admin when a new contact is added
@receiver(post_save, sender=Contact)
def notify_admin_on_new_contact(sender, instance, created, **kwargs):
    if created:
        send_mail(
            'New Contact Added',
            f"A new contact '{instance.name}' was added by {instance.user.username}.",
            settings.DEFAULT_FROM_EMAIL,
            [settings.ADMIN_EMAIL],
            fail_silently=False,
        )
