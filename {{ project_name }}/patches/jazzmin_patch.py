"""
Patch para eliminar o log 'Could not reverse url from <email>'
gerado pelo Jazzmin quando tenta criar link do usuário logado.
"""

from django.urls import reverse as django_reverse
import jazzmin.utils as jazzmin_utils


def safe_reverse(*args, **kwargs):
    """Intercepta reverses feitos pelo Jazzmin e ignora falhas."""
    try:
        return django_reverse(*args, **kwargs)
    except Exception:
        return "#"  # link neutro e seguro


# 🩹 Aplica o patch: substitui o reverse interno do Jazzmin por nossa versão segura
jazzmin_utils.reverse = safe_reverse
