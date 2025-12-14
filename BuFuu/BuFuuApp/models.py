# models.py
from django.db import models
from django.contrib.auth.models import User

class Producto(models.Model):
    nombre = models.CharField(max_length=255)
    precio = models.PositiveIntegerField(default=0)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    estrellas = models.PositiveIntegerField(default=0)

    def save(self, *args, **kwargs):
        if self.estrellas < 0:
            self.estrellas = 0
        elif self.estrellas > 5:
            self.estrellas = 5
        super().save(*args, **kwargs)

class Carrito(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    productos = models.ManyToManyField(Producto, through='ItemCarrito')
    def __str__(self):
        return f"Carrito de {self.user.username}"

class ItemCarrito(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    carrito = models.ForeignKey(Carrito, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.carrito.cantidad_total = sum(item.cantidad for item in self.carrito.itemcarrito_set.all())
        self.carrito.save()

    def delete(self, *args, **kwargs):
        carrito = self.carrito
        super().delete(*args, **kwargs)
        carrito.cantidad_total = sum(item.cantidad for item in carrito.itemcarrito_set.all())
        carrito.save()

    def __str__(self):
        return f"{self.cantidad} x {self.producto.nombre}"
    