from django.db import models


class SiteConfiguration(models.Model):
    """Configurações básicas e reutilizáveis do site."""

    site_title = models.CharField(
        max_length=150,
        default="Digitalizador de Ideias",
        verbose_name="Título do site",
    )
    logo = models.ImageField(
        upload_to="configurations/",
        null=True,
        blank=True,
        verbose_name="Logo principal",
    )
    favicon = models.ImageField(
        upload_to="configurations/",
        null=True,
        blank=True,
        verbose_name="Favicon",
    )
    email_contact = models.EmailField(
        max_length=150,
        blank=True,
        verbose_name="E-mail de contato",
    )
    social_instagram = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Instagram",
    )
    social_linkedin = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="LinkedIn",
    )
    footer_text = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Texto do rodapé",
    )
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Última atualização")

    class Meta:
        verbose_name = "Configuração do Site"
        verbose_name_plural = "Configurações do Site"

    def __str__(self):
        return self.site_title
