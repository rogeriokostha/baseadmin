from django.shortcuts import redirect
from django.urls import reverse, NoReverseMatch
from django.utils.deprecation import MiddlewareMixin


class RequireCompleteProfileMiddleware(MiddlewareMixin):
    """
    Redireciona usuários logados com perfil incompleto
    para a página de completar perfil.
    """

    def process_request(self, request):
        # Ignora usuários anônimos
        if not request.user.is_authenticated:
            return None

        # Ignora requisições do admin, API e páginas públicas
        path = request.path
        if (
            path.startswith("/admin")
            or path.startswith("/api")
            or "static" in path
            or "media" in path
        ):
            return None

        # Tenta resolver a URL de completar perfil com segurança
        try:
            completar_perfil_url = reverse("accounts:completar_perfil")
        except NoReverseMatch:
            # Se a rota não existir, ignora o redirecionamento
            return None

        # Evita loop: se já estiver na tela de completar perfil, não redireciona
        if path.startswith(completar_perfil_url):
            return None

        # Verifica se o perfil está completo
        profile = getattr(request.user, "profile", None)
        if profile and not profile.is_complete():
            return redirect(completar_perfil_url)

        return None
