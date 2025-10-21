from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from .models import User, Profile
from django.contrib.admin import SimpleListFilter
from django.db.models import Q


# ==========================================================
# ⚙️ Filtro personalizado: Perfis incompletos
# ==========================================================
class PerfilIncompletoFilter(SimpleListFilter):
    title = "Perfis incompletos ⚠️"
    parameter_name = "perfil_incompleto"

    def lookups(self, request, model_admin):
        return [
            ("sim", "Somente perfis incompletos"),
        ]

    def queryset(self, request, queryset):
        if self.value() == "sim":
            return queryset.filter(Q(cpf__isnull=True) | Q(phone_number__isnull=True))
        return queryset


# ==========================================================
# 👤 Usuários
# ==========================================================
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (
        "email",
        "nome_completo",
        "ativo",
        "equipe",
        "administrador",
        "data_cadastro",
    )
    list_filter = ("is_active", "is_staff", "is_superuser")
    search_fields = ("email", "first_name", "last_name")
    ordering = ("-date_joined",)

    fieldsets = (
        ("🔐 Informações de Login", {"fields": ("email", "password")}),
        ("👤 Informações Pessoais", {"fields": ("first_name", "last_name")}),
        (
            "⚙️ Permissões e Acessos",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        ("🕓 Datas Importantes", {"fields": ("last_login", "date_joined")}),
    )

    add_fieldsets = (
        (
            "🆕 Criar novo usuário",
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "first_name",
                    "last_name",
                    "password1",
                    "password2",
                    "is_active",
                    "is_staff",
                    "is_superuser",
                ),
            },
        ),
    )

    readonly_fields = ("date_joined", "last_login")

    def nome_completo(self, obj):
        return f"{obj.first_name} {obj.last_name}".strip() or "-"

    nome_completo.short_description = "Nome completo"

    def ativo(self, obj):
        return obj.is_active

    ativo.short_description = "Ativo"
    ativo.boolean = True

    def equipe(self, obj):
        return obj.is_staff

    equipe.short_description = "Membro da equipe"
    equipe.boolean = True

    def administrador(self, obj):
        return obj.is_superuser

    administrador.short_description = "Administrador"
    administrador.boolean = True

    def data_cadastro(self, obj):
        return obj.date_joined.strftime("%d/%m/%Y %H:%M")

    data_cadastro.short_description = "Data de cadastro"

    User._meta.get_field("is_active").verbose_name = "Usuário ativo"
    User._meta.get_field("is_staff").verbose_name = "Membro da equipe"
    User._meta.get_field("is_superuser").verbose_name = "Administrador do sistema"


# ==========================================================
# 🧩 Perfis
# ==========================================================
class CidadeFilter(SimpleListFilter):
    title = "Cidade"
    parameter_name = "cidade"

    def lookups(self, request, model_admin):
        from locations.models import City

        cidades = City.objects.all().order_by("name")
        return [(c.id, c.name) for c in cidades]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(address__city__id=self.value())
        return queryset


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        "usuario",
        "cpf",
        "telefone",
        "cidade",
        "estado",
        "ativo",
        "data_criacao",
    )

    search_fields = (
        "user__email",
        "user__first_name",
        "user__last_name",
        "cpf",
        "phone_number",
    )
    list_filter = (
        PerfilIncompletoFilter,
        "user__is_active",
        "address__city__state",
        CidadeFilter,
    )
    ordering = ("-user__date_joined",)
    list_select_related = ("user", "address__city__state")

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related("user", "address__city__state")

    fieldsets = (
        ("👤 Dados do Usuário", {"fields": ("user", "photo_url")}),
        (
            "📞 Contato e Identificação",
            {"fields": ("cpf", "phone_number", "birth_date")},
        ),
        ("🏠 Endereço", {"fields": ("address",)}),
    )

    readonly_fields = ("data_criacao",)

    # ------------------------------
    # 🧠 Campos derivados
    # ------------------------------
    def usuario(self, obj):
        return obj.user.get_full_name() or obj.user.email

    usuario.short_description = "Usuário"

    def telefone(self, obj):
        return obj.phone_number or "-"

    telefone.short_description = "Telefone"

    def cidade(self, obj):
        if obj.address and obj.address.city:
            return obj.address.city.name
        return "-"

    cidade.short_description = "Cidade"

    def estado(self, obj):
        if obj.address and obj.address.city and obj.address.city.state:
            return obj.address.city.state.uf
        return "-"

    estado.short_description = "Estado"

    def ativo(self, obj):
        return obj.user.is_active

    ativo.short_description = "Ativo"
    ativo.boolean = True

    def data_criacao(self, obj):
        return obj.user.date_joined.strftime("%d/%m/%Y %H:%M")

    data_criacao.short_description = "Data de criação"

    # ------------------------------
    # ⚠️ Alerta visual no painel
    # ------------------------------
    def changelist_view(self, request, extra_context=None):
        """Adiciona alerta no topo do admin mostrando perfis incompletos."""
        response = super().changelist_view(request, extra_context=extra_context)
        if hasattr(response, "context_data"):
            incompletos = (
                self.get_queryset(request).filter(cpf__isnull=True).count()
                + self.get_queryset(request).filter(phone_number__isnull=True).count()
            )
            if incompletos > 0:
                response.context_data["title"] += f" ⚠ ({incompletos} incompletos)"
        return response

    def get_model_perms(self, request):
        """Adiciona o número de perfis incompletos no menu lateral do Jazzmin."""
        perms = super().get_model_perms(request)
        if perms.get("view", False):
            count = (
                Profile.objects.filter(cpf__isnull=True).count()
                + Profile.objects.filter(phone_number__isnull=True).count()
            )
            self.verbose_name_plural = (
                f"Perfis ({count} incompletos)" if count > 0 else "Perfis"
            )
        return perms

    class Meta:
        verbose_name = "Perfil"
        verbose_name_plural = "Perfis"
