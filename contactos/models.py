from django.db import models

# Create your models here.
class Contacto(models.Model):
    nombre = models.CharField(max_length=40)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20)
    asunto = models.CharField(max_length=150)
    mensaje = models.TextField()
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} ({self.correo})"