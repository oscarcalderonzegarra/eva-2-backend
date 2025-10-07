from django.shortcuts import render, redirect
from .models import ArticuloVehiculo
from .forms import ArticuloForm

def index(request):
    return render(request, 'index.html')

def listado(request):
    articulos = ArticuloVehiculo.objects.all()
    return render(request, 'listado.html', {'articulos': articulos})

def crear(request):
    if request.method == 'POST':
        formulario = ArticuloForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            return redirect('listado')
    else:
        formulario = ArticuloForm()
    return render(request, 'crear.html', {'formulario': formulario})


def eliminar(request, id):
    articulo = ArticuloVehiculo.objects.get(id=id)
    articulo.delete()
    return redirect('listado')
def nosotros(request):
    return render(request, 'nosotros.html')
from django.shortcuts import render

def inicio(request):
    return render(request, 'index.html')

