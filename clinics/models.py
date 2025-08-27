# clinics/models.py
from django.db import models

class Clinic(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Clínica"
        verbose_name_plural = "Clínicas"


class Paciente(models.Model):
    clinic = models.ForeignKey(Clinic, on_delete=models.CASCADE, related_name="pacientes")
    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()
    ubicacion = models.CharField(max_length=200)  # o un FK a Ubigeo, si ya tienes el modelo

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Paciente"
        verbose_name_plural = "Pacientes"
