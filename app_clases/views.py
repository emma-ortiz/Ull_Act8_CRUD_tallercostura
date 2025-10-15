from django.shortcuts import render, redirect, get_object_or_404
from .models import Clases


def index(request):
	clases = Clases.objects.all()  # Corregir mayúsculas en la variable
	return render(request, 'listar_clases.html', {'clases': clases})  # Cambiar plantilla a 'listar_clases.html'


# Ver clase
def listar_clases(request, id):
	clase = get_object_or_404(Clases, id=id)
	return render(request, 'listar_clases.html', {'clase': clase})


# Agregar clase
def agregar_clases(request):
	if request.method == 'POST':
		nombre = request.POST['nombre']
		descripcion = request.POST['descripcion']
		duracion = request.POST['duracion']
		capacidad = request.POST['capacidad']
		nivel = request.POST['nivel']
		# Crear una nueva clase y guardarla en la base de datos
		nueva_clase = Clases(
			nombre=nombre,
			descripcion=descripcion,
			duracion=duracion,
			capacidad=capacidad,
			nivel=nivel
		)
		nueva_clase.save()
		return redirect('inicio')
	return render(request, 'agregar_clases.html')


# Editar clase
def editar_clases(request, id):
	clase = get_object_or_404(Clases, id=id)  # Cambiar "profesor" por "clase"
	if request.method == 'POST':
		clase.nombre = request.POST['nombre']
		clase.descripcion = request.POST['descripcion']
		clase.duracion = request.POST['duracion']
		clase.capacidad = request.POST['capacidad']
		clase.nivel = request.POST['nivel']
		clase.save()  # Guardar los cambios en la base de datos
		return redirect('inicio')
	return render(request, 'editar_clases.html', {'clase': clase})  # Cambiar plantilla a 'editar_clase.html'


# Borrar clase
def borrar_clases(request, id):
	clase = get_object_or_404(Clases, id=id)
	if request.method == 'POST':
		clase.delete()
		return redirect('inicio')
	return render(request, 'borrar_clases.html', {'clase': clase})  # Cambiar plantilla a 'borrar_clase.html'