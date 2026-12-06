from django.contrib import admin
from .models import Mesero, Plato, Comensal, Pedido


@admin.register(Mesero)
class MeseroAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "nacionalidad", "edad")
    search_fields = ("nombre",)
    list_filter = ("nacionalidad",)


@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "precio")
    search_fields = ("nombre",)
    ordering = ("precio",)


@admin.register(Comensal)
class ComensalAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "apellido", "dni")
    search_fields = ("nombre", "dni")


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ("id", "fecha", "comensal", "mesero", "plato")
    list_filter = ("fecha", "mesero")
    list_select_related = ("comensal", "mesero", "plato")
