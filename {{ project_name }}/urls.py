from {{ project_name }}.admin import custom_admin_site
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views import dashboard_metrics, users_chart_data, users_by_city_chart

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from accounts.views import CustomTokenObtainPairView

urlpatterns = [
    # Gráficos e métricas do dashboard admin
    path("admin/chart/users/", users_chart_data, name="users_chart_data"),
    path("admin/chart/users-by-city/", users_by_city_chart, name="users_by_city_chart"),
    path("admin/dashboard/metrics/", dashboard_metrics, name="dashboard_metrics"),

    # Painel administrativo customizado
    path("admin/", custom_admin_site.urls),

    # Endpoints de autenticação e APIs principais
    path("api/accounts/", include(("accounts.urls", "accounts"), namespace="accounts")),
    path("api/locations/", include("locations.urls")),
    path("api/configurations/", include("configurations.urls")),

    # Documentação da API (DRF Spectacular)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]

# Servir arquivos estáticos e de mídia no modo DEBUG
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
