from django.contrib import admin
from .models import Clinic, Paciente

class PacienteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "edad", "clinic", "ubicacion")

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(clinic=request.user.tenant)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "ubicacion" and not request.user.is_superuser:
            kwargs["queryset"] = db_field.related_model.objects.filter(
                tenant=request.user.tenant
            )
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

admin.site.register(Clinic)
admin.site.register(Paciente, PacienteAdmin)
