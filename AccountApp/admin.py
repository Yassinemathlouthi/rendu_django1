from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .forms import DoctorAddForm, PatientAddForm, SpecialtyAddForm, UserAddForm
from .models import Doctor, Patient, Specialty, User


@admin.register(User)
class AccountUserAdmin(UserAdmin):
    add_form = UserAddForm


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    form = SpecialtyAddForm


class CabinetUserAdmin(UserAdmin):
    add_form_template = 'admin/AccountApp/role_add_form.html'
    add_fieldsets = UserAdmin.add_fieldsets + (UserAdmin.fieldsets[1],)
    fieldsets = UserAdmin.fieldsets[:2]
    identifier_field = None

    def get_readonly_fields(self, request, obj=None):
        fields = super().get_readonly_fields(request, obj)
        if obj is not None:
            return (*fields, self.identifier_field)
        return fields


@admin.register(Doctor)
class DoctorAdmin(CabinetUserAdmin):
    add_form = DoctorAddForm
    professional_fieldset = (
        'Informations professionnelles',
        {'fields': ('license_number', 'phone', 'specialties')},
    )
    add_fieldsets = CabinetUserAdmin.add_fieldsets + (professional_fieldset,)
    fieldsets = CabinetUserAdmin.fieldsets + (professional_fieldset,)
    identifier_field = 'license_number'
    list_display = ('username', 'first_name', 'last_name', 'license_number')


@admin.register(Patient)
class PatientAdmin(CabinetUserAdmin):
    add_form = PatientAddForm
    patient_fieldset = (
        'Informations du patient',
        {'fields': ('national_id', 'phone', 'birth_date')},
    )
    add_fieldsets = CabinetUserAdmin.add_fieldsets + (patient_fieldset,)
    fieldsets = CabinetUserAdmin.fieldsets + (patient_fieldset,)
    identifier_field = 'national_id'
    list_display = ('username', 'first_name', 'last_name')
