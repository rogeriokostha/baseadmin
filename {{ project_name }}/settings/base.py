from pathlib import Path
import os

# 🧱 Diretório base do projeto
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# ⚙️ Configurações básicas
SECRET_KEY = os.environ.get("SECRET_KEY", "chave-super-secreta")

# Cada ambiente define DEBUG e ALLOWED_HOSTS
DEBUG = True
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

# 🌎 Idioma e fuso horário
LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"
USE_I18N = True
USE_TZ = True

# 🧩 Aplicativos principais
INSTALLED_APPS = [
    "jazzmin",  # Tema customizado para o admin
    # Django apps padrões
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "corsheaders",
    # Django REST Framework
    "rest_framework",
    "drf_spectacular",
    # Apps do projeto
    "accounts.apps.AccountsConfig",
    "locations",
    "configurations",
]

# ⚙️ Middlewares padrão
MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "accounts.middleware.require_complete_profile.RequireCompleteProfileMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# 👤 Modelo de usuário customizado
AUTH_USER_MODEL = "accounts.User"

# 🔗 URLs e WSGI
ROOT_URLCONF = "{{ project_name }}.urls"
WSGI_APPLICATION = "{{ project_name }}.wsgi.application"

# 🎨 Templates
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "DIRS": [BASE_DIR / "{{ project_name }}" / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# 🌐 CORS
CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOW_CREDENTIALS = True

# 📂 Arquivos estáticos e mídia
STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

# 🧾 Logs
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "[{levelname}] {asctime} {name}: {message}",
            "style": "{",
        },
        "simple": {"format": "[{levelname}] {message}", "style": "{"},
    },
    "handlers": {
        "console": {"class": "logging.StreamHandler", "formatter": "simple"},
        "file": {
            "class": "logging.FileHandler",
            "filename": LOG_DIR / "django.log",
            "formatter": "verbose",
        },
        "errors": {
            "class": "logging.FileHandler",
            "filename": LOG_DIR / "errors.log",
            "formatter": "verbose",
            "level": "WARNING",
        },
    },
    "loggers": {
        "django": {
            "handlers": ["console", "file", "errors"],
            "level": "INFO",
            "propagate": True,
        },
        "django.request": {
            "handlers": ["errors"],
            "level": "ERROR",
            "propagate": False,
        },
    },
}

# 📘 Documentação automática via DRF Spectacular
SPECTACULAR_SETTINGS = {
    "TITLE": "API Base - Digitalizador",
    "DESCRIPTION": "Documentação automática da API base com autenticação JWT.",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
    "SWAGGER_UI_SETTINGS": {"deepLinking": True, "persistAuthorization": True},
    "COMPONENT_SPLIT_REQUEST": True,
    "SECURITY": [{"BearerAuth": []}],
    "COMPONENTS": {
        "securitySchemes": {
            "BearerAuth": {
                "type": "http",
                "scheme": "bearer",
                "bearerFormat": "JWT",
                "description": "Cole aqui seu token JWT no formato: **Bearer <token>**",
            },
        },
    },
}

# 🧩 Configurações padrão do Django REST Framework
REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication"
    ],
}

# 📧 E-mail (modo dev = console)
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = "no-reply@digitalizadordeideias.com.br"

# 🎨 Personalização do Painel Administrativo (Jazzmin)
JAZZMIN_SETTINGS = {
    # 🏷️ Identidade
    "site_title": "Painel | Digitalizador de Ideias",
    "site_header": "Digitalizador de Ideias",
    "site_brand": "Digitalizador Base",
    "welcome_sign": "Bem-vindo ao Painel Administrativo",
    "copyright": " Digitalizador de Ideias",
    # 👤 Usuário
    "user_avatar": None,
    "show_user_menu": False,
    # 🔍 Pesquisa global (vazio para evitar warnings)
    "search_model": [],
    # 🧭 Ícones dos menus laterais (completo e estável)
    "icons": {
        "accounts": "fas fa-user-shield",
        "accounts.User": "fas fa-user",
        "locations": "fas fa-map-marker-alt",
        "locations.Address": "fas fa-map-pin",
        "locations.City": "fas fa-city",
        "locations.State": "fas fa-flag",
        "locations.Country": "fas fa-globe",
        "configurations": "fas fa-cogs",
        "configurations.SiteConfiguration": "fas fa-tools",
        "auth.Group": "fas fa-users",
    },
    # 🗂️ Ordem dos apps e modelos no menu lateral
    "order_with_respect_to": [
        "accounts",
        "accounts.User",
        "locations",
        "locations.Address",
        "locations.City",
        "locations.State",
        "locations.Country",
        "configurations",
        "configurations.SiteConfiguration",
        "auth",
        "auth.Group",
    ],
    # 🔗 Links rápidos no topo
    "topmenu_links": [
        {"name": "Documentação da API", "url": "/api/docs/", "new_window": True},
        {
            "name": "Repositório",
            "url": "https://github.com/digitalizadordeideias",
            "new_window": True,
        },
    ],
    # ⚙️ Layout geral
    "navigation_expanded": True,
    "show_sidebar": True,
    "show_ui_builder": False,
    "related_modal_active": True,
}

# 💅 Tema visual aprimorado
JAZZMIN_UI_TWEAKS = {
    "theme": "flatly",
    "dark_mode_theme": "darkly",
    "navbar": "navbar-dark bg-primary",
    "sidebar": "sidebar-dark-primary",
    "brand_colour": "navbar-dark",
    "accent": "accent-info",
    "footer_fixed": True,
    "actions_sticky_top": True,
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-secondary",
        "success": "btn-success",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
    },
}

# ============================================
# 📁 Configurações de arquivos estáticos e mídia
# ============================================

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
