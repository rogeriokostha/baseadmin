# accounts/apps.py
import logging
from django.apps import AppConfig

logger = logging.getLogger(__name__)


class AccountsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "accounts"
    verbose_name = "Contas"

    def ready(self):
        # Log para confirmar que o app foi carregado
        logger.warning(
            "🔧 [apps] AccountsConfig.ready() carregado - registrando signals..."
        )

        # Import tardio para evitar import circular
        from django.db.models.signals import post_save
        from accounts.models import User
        from accounts.signals import create_user_profile, save_user_profile

        # Desconecta possíveis registros antigos e conecta explicitamente
        post_save.disconnect(
            receiver=create_user_profile,
            sender=User,
            dispatch_uid="accounts_create_user_profile",
        )
        post_save.disconnect(
            receiver=save_user_profile,
            sender=User,
            dispatch_uid="accounts_save_user_profile",
        )

        post_save.connect(
            create_user_profile,
            sender=User,
            dispatch_uid="accounts_create_user_profile",
        )
        post_save.connect(
            save_user_profile, sender=User, dispatch_uid="accounts_save_user_profile"
        )

        logger.warning("✅ [apps] Signals conectados ao sender=accounts.User")
