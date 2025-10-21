from django.contrib import admin
from .models import SiteConfiguration


@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(admin.ModelAdmin):
    list_display = ("site_title", "email_contact", "updated_at")
    readonly_fields = ("updated_at",)
    fieldsets = (
        (
            "Identidade Visual",
            {
                "fields": ("site_title", "logo", "favicon"),
            },
        ),
        (
            "Contato e Redes Sociais",
            {
                "fields": ("email_contact", "social_instagram", "social_linkedin"),
            },
        ),
        (
            "Rodapé",
            {
                "fields": ("footer_text",),
            },
        ),
        (
            "Sistema",
            {
                "fields": ("updated_at",),
            },
        ),
    )

    def has_add_permission(self, request):
        """Permitir apenas uma configuração"""
        return not SiteConfiguration.objects.exists()
