from .base import *
from datetime import timedelta

# ⚙️ Configurações de desenvolvimento
DEBUG = True
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

# 🌐 CORS liberado em ambiente local
CORS_ALLOW_ALL_ORIGINS = True

# 💾 Banco de dados local — sempre SQLite
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# 📧 E-mails exibidos no terminal
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = "Digitalizador <no-reply@digitalizador.com>"

# 📦 DRF - Configurações adicionais
REST_FRAMEWORK["DEFAULT_RENDERER_CLASSES"] = [
    "rest_framework.renderers.JSONRenderer",
    "rest_framework.renderers.BrowsableAPIRenderer",
]

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=8),  # ⇦ mude aqui (ex.: 8h para dev)
    "REFRESH_TOKEN_LIFETIME": timedelta(days=30),  # ⇦ mude aqui (ex.: 30 dias)
    # opções úteis enquanto desenvolve:
    "ROTATE_REFRESH_TOKENS": False,
    "BLACKLIST_AFTER_ROTATION": False,
    "UPDATE_LAST_LOGIN": True,
    # se quiser permitir em http (sem https) só em dev:
    "AUTH_TOKEN_CLASSES": ("rest_framework_simplejwt.tokens.AccessToken",),
}
