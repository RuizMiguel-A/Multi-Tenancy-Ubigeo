from django.db import models

class Ubigeo(models.Model):
    codigo = models.CharField(max_length=6, unique=True)
    departamento = models.CharField(max_length=100)
    provincia = models.CharField(max_length=100)
    distrito = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.distrito}, {self.provincia}, {self.departamento}"
    
    class Meta:
        verbose_name = "Ubigeo"
        verbose_name_plural = "Ubigeos"