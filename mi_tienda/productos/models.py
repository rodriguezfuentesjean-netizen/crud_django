from django.db import models
from django.urls import reverse

class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)   # opcional
    updated_at = models.DateTimeField(auto_now=True)       # opcional

    def __str__(self):
        return self.nombre

    def get_absolute_url(self):
        # usada por CreateView/UpdateView para redirigir al detail
        return reverse('productos:producto_detail', args=[str(self.pk)])

