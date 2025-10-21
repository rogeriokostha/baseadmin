from django.apps import AppConfig


class CoreBaseConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "{{ project_name }}"
    verbose_name = "Núcleo do Projeto"

    def ready(self):
        """
        Executa patches e integrações apenas após o carregamento completo dos apps.
        """
        try:
            import core_base.patches.jazzmin_patch
        except Exception as e:
            # evita travar o servidor se o patch falhar
            import logging

            logging.warning(f"[JAZZMIN PATCH WARNING] {e}")
