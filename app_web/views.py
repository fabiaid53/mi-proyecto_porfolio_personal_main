from django.shortcuts import render


def inicio(request):
    contexto = {
        "nombre": "Fabiana",
        "titulo": "Tecnología, Datos e Inteligencia Artificial",
        "descripcion": "Este es mi sitio web personal",
        "certificaciones": [
            "AWS Cloud Fundamentals",
            "Power BI",
            "Java",
            "SQL",
            "Diseño de Prompts Estratégicos",
            "Inteligencia Artificial",
        ],
    }
    return render(request, "app_web/index.html", contexto)

# Create your views here.
