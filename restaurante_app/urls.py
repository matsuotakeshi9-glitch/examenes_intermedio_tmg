from django.urls import path
from . import views

app_name = "restaurante_app"
urlpatterns = [
    path("platos/", views.lista_platos, name="lista_platos"),
    path("pedidos/estadisticas/", views.estadisticas_pedidos, name="estadisticas_pedidos"),
    path("pedidos/", views.PedidoListView.as_view(), name="pedido_list"),
    path("pedidos/crear/", views.PedidoCreateView.as_view(), name="pedido_create"),
    path("pedidos/<int:pk>/", views.PedidoDetailView.as_view(), name="pedido_detail"),
    path("pedidos/<int:pk>/editar/", views.PedidoUpdateView.as_view(), name="pedido_update"),
    path("pedidos/<int:pk>/eliminar/", views.PedidoDeleteView.as_view(), name="pedido_delete"),
]
