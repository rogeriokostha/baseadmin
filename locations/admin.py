from django.contrib import admin
from .models import Country, State, City, Address


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ("name", "code")
    search_fields = ("name", "code")
    ordering = ("name",)
    verbose_name = "País"
    verbose_name_plural = "Países"


@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    list_display = ("name", "uf", "country")
    search_fields = ("name", "uf")
    list_filter = ("country",)
    ordering = ("country__name", "name")
    verbose_name = "Estado"
    verbose_name_plural = "Estados"


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ("name", "state", "uf", "country")
    search_fields = ("name", "state__name", "state__uf")
    list_filter = ("state__country", "state")
    ordering = ("state__name", "name")
    verbose_name = "Cidade"
    verbose_name_plural = "Cidades"

    # 🧠 Campos calculados para exibição
    def uf(self, obj):
        return obj.state.uf

    uf.short_description = "UF"

    def country(self, obj):
        return obj.state.country.name

    country.short_description = "País"


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = (
        "street",
        "number",
        "district",
        "city",
        "state",
        "country",
        "zip_code",
    )
    search_fields = ("street", "district", "city__name", "postal_code")
    list_filter = ("city__state__country", "city__state")
    ordering = ("city__state__name", "city__name")

    verbose_name = "Endereço"
    verbose_name_plural = "Endereços"

    def state(self, obj):
        return obj.city.state.name

    state.short_description = "Estado"

    def country(self, obj):
        return obj.city.state.country.name

    country.short_description = "País"

    # 🧠 Campo derivado de CEP
    def zip_code(self, obj):
        return getattr(obj, "postal_code", None) or "-"

    zip_code.short_description = "CEP"
