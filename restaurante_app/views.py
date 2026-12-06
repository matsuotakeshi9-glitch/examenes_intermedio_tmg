from django.shortcuts import render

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
