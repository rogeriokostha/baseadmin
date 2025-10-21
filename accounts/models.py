from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser,
    PermissionsMixin,
    BaseUserManager,
)
from django.conf import settings
from locations.models import Address
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


class CustomUserManager(BaseUserManager):
    """Gerenciador de usuários personalizado com e-mail como identificador"""

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("O campo de e-mail é obrigatório.")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superusuário deve ter is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superusuário deve ter is_superuser=True.")

        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """Modelo de usuário base do sistema"""

    email = models.EmailField(unique=True, max_length=255)
    first_name = models.CharField("nome", max_length=150, blank=True)
    last_name = models.CharField("sobrenome", max_length=150, blank=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)

    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = "Usuário"
        verbose_name_plural = "Usuários"

    def get_full_name(self):
        """Retorna o nome completo, ou o e-mail se não houver nome cadastrado."""
        full_name = f"{self.first_name} {self.last_name}".strip()
        return full_name or self.email

    def get_short_name(self):
        """Retorna o primeiro nome, ou o e-mail se não houver."""
        return self.first_name or self.email

    def __str__(self):
        return self.email


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name="Usuário",
    )
    cpf = models.CharField("CPF", max_length=14, blank=True, null=True)
    phone_number = models.CharField("Telefone", max_length=20, blank=True, null=True)
    birth_date = models.DateField("Data de nascimento", blank=True, null=True)
    address = models.ForeignKey(
        Address,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="profiles",
        verbose_name="Endereço",
    )
    photo_url = models.URLField("Foto de perfil (URL)", blank=True, null=True)

    # Data automática
    created_at = models.DateTimeField("Criado em", auto_now_add=True)
    updated_at = models.DateTimeField("Atualizado em", auto_now=True)

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.email}"

    class Meta:
        verbose_name = "Perfil"
        verbose_name_plural = "Perfis"
        ordering = ["-created_at"]


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name=_("Usuário"),
    )
    cpf = models.CharField(_("CPF"), max_length=14, blank=True, null=True)
    phone_number = models.CharField(_("Telefone"), max_length=20, blank=True, null=True)
    birth_date = models.DateField(_("Data de nascimento"), blank=True, null=True)
    address = models.ForeignKey(
        Address,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="profiles",
        verbose_name=_("Endereço"),
    )
    photo_url = models.URLField(_("Foto de perfil (URL)"), blank=True, null=True)

    created_at = models.DateTimeField(_("Criado em"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Atualizado em"), auto_now=True)

    class Meta:
        verbose_name = _("Perfil")
        verbose_name_plural = _("Perfis")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.email}"

    # ✅ Regras para considerar o perfil “completo”
    def is_complete(self) -> bool:
        """
        Ajuste as regras conforme o negócio:
        - CPF preenchido
        - Telefone preenchido
        - Endereço associado (com Cidade/Estado/CEP válidos)
        """
        if not (self.cpf and self.phone_number and self.address):
            return False

        city = getattr(self.address, "city", None)
        has_city = bool(city and getattr(city, "name", None))
        has_state = bool(city and getattr(city, "state", None))
        has_zip = bool(
            getattr(self.address, "postal_code", None)
            or getattr(self.address, "zip_code", None)
        )

        return has_city and has_state and has_zip
