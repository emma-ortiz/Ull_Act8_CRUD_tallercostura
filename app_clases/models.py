from django.db import models

class Clases(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    duracion = models.IntegerField()  # Duración en minutos
    capacidad = models.IntegerField()
    nivel = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre