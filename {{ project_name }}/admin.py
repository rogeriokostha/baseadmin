from django.contrib import admin
from django.contrib.auth import get_user_model
from django.template.response import TemplateResponse
from django.urls import path
from django.utils import timezone
from locations.models import City
from configurations.models import SiteConfiguration


User = get_user_model()


class CustomAdminSite(admin.AdminSite):
    site_header = "Digitalizador de Ideias"
    site_title = "Painel Administrativo"
    index_title = "Dashboard"
    enable_nav_sidebar = False
    show_recent_actions = False

    def each_context(self, request):
        """
        Corrige contexto do admin removendo qualquer URL reversa do usuário logado
        para evitar logs 'Could not reverse url from <email>'.
        """
        context = super().each_context(request)

        user = getattr(request, "user", None)
        if user:
            if hasattr(user, "get_absolute_url"):
                delattr(user, "get_absolute_url")
            if hasattr(user, "get_admin_url"):
                delattr(user, "get_admin_url")

        context["user_avatar"] = None
        context["show_user_menu"] = False

        return context

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path("", self.admin_view(self.dashboard_view), name="index"),
        ]
        return custom_urls + urls

    def dashboard_view(self, request):
        """
        Renderiza o dashboard principal com métricas.
        """
        context = dict(
            self.each_context(request),
            users_count=User.objects.count(),
            cities_count=City.objects.count(),
            configs_count=SiteConfiguration.objects.count(),
            last_update=timezone.now().strftime("%d/%m/%Y %H:%M"),
        )
        return TemplateResponse(request, "admin/index.html", context)


# 🔹 Instância do Admin personalizado
custom_admin_site = CustomAdminSite(name="custom_admin")

# 🔹 Registra automaticamente todos os modelos do admin padrão
#    Isso restaura o menu lateral completo (Contas, Endereços, Configurações etc.)
from django.contrib.admin.sites import site as default_admin_site

for model, model_admin in default_admin_site._registry.items():
    custom_admin_site.register(model, model_admin.__class__)
