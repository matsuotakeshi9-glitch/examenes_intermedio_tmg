from django.db.models import Count
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .models import Pedido, Plato

# Lista de platos definida directamente en el código (hardcodeada)
PLATOS = [
    {"nombre": "Ceviche clásico", "precio": 32.00},
    {"nombre": "Lomo saltado", "precio": 35.50},
    {"nombre": "Ají de gallina", "precio": 24.00},
    {"nombre": "Causa limeña", "precio": 18.00},
    {"nombre": "Papa a la huancaína", "precio": 15.00},
    {"nombre": "Arroz con leche", "precio": 9.50},
]


def lista_platos(request):
    contexto = {
        "restaurante": "Restaurante El Buen Sabor",
        "platos": PLATOS,
    }
    return render(request, "restaurante_app/lista_platos.html", contexto)


# a) Consultas mediante ORM (vista basada en función)
def estadisticas_pedidos(request):
    # 1) Platos con precio mayor a S/ 20, de mayor a menor precio
    platos_caros = Plato.objects.filter(precio__gt=20).order_by("-precio")

    # 2) Pedidos atendidos por meseros de nacionalidad peruana
    pedidos_peruanos = (
        Pedido.objects.filter(mesero__nacionalidad__iexact="peruana")
        .select_related("comensal", "mesero", "plato")
        .order_by("-fecha", "-id")
    )

    # 3) Cantidad total de pedidos registrados
    total_pedidos = Pedido.objects.aggregate(total=Count("id"))["total"]

    contexto = {
        "platos_caros": platos_caros,
        "pedidos_peruanos": pedidos_peruanos,
        "total_pedidos": total_pedidos,
        "total_pedidos_peruanos": pedidos_peruanos.count(),
    }
    return render(request, "restaurante_app/estadisticas_pedidos.html", contexto)


# b) Listado (ListView), del más reciente al más antiguo
class PedidoListView(ListView):
    model = Pedido
    template_name = "restaurante_app/pedido_list.html"
    context_object_name = "pedidos"

    def get_queryset(self):
        return Pedido.objects.select_related("comensal", "mesero", "plato").order_by("-fecha", "-id")

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["total_pedidos"] = self.object_list.count()
        return contexto


# c) Detalle (DetailView)
class PedidoDetailView(DetailView):
    model = Pedido
    template_name = "restaurante_app/pedido_detail.html"
    context_object_name = "pedido"

    def get_queryset(self):
        return Pedido.objects.select_related("comensal", "mesero", "plato")


# d) Registro (CreateView)
class PedidoCreateView(CreateView):
    model = Pedido
    fields = ["fecha", "comensal", "mesero", "plato"]
    template_name = "restaurante_app/pedido_form.html"
    success_url = reverse_lazy("restaurante_app:pedido_list")

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["fecha"].widget.input_type = "date"
        return form

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["titulo"] = "Nuevo pedido"
        return contexto


# e) Actualización (UpdateView)
class PedidoUpdateView(UpdateView):
    model = Pedido
    fields = ["fecha", "comensal", "mesero", "plato"]
    template_name = "restaurante_app/pedido_form.html"
    success_url = reverse_lazy("restaurante_app:pedido_list")

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["fecha"].widget.input_type = "date"
        return form

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["titulo"] = f"Editar pedido N.º {self.object.pk:03d}"
        return contexto


# f) Eliminación (DeleteView con confirmación)
class PedidoDeleteView(DeleteView):
    model = Pedido
    template_name = "restaurante_app/pedido_confirm_delete.html"
    context_object_name = "pedido"
    success_url = reverse_lazy("restaurante_app:pedido_list")
