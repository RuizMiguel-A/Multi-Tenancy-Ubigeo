from django.db import models
from clinics.models import Clinic
from pacientes.models import Paciente
from ubigeo.models import Ubigeo

class Tenant(models.Model):
    name = models.CharField(max_length=100)
    domain = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class Cita(models.Model):
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    ubicacion = models.ForeignKey(Ubigeo, on_delete=models.SET_NULL, null=True)
    fecha = models.DateTimeField()

    def __str__(self):
        return f"Cita de {self.paciente.nombre} ({self.fecha})"
