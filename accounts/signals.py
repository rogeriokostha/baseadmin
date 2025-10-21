# accounts/signals.py
import logging
from django.db.models.signals import post_save
from django.dispatch import receiver
from accounts.models import User, Profile

logger = logging.getLogger(__name__)


@receiver(post_save, sender=User, dispatch_uid="accounts_create_user_profile")
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        logger.info("🟢 [signals] Criando Profile para %s", instance.email)
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User, dispatch_uid="accounts_save_user_profile")
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, "profile"):
        logger.info("🟡 [signals] Salvando Profile existente de %s", instance.email)
        instance.profile.save()
