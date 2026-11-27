from django import forms
from django.contrib.auth.forms import AdminUserCreationForm

from .models import Doctor, Patient, Specialty, User


class AccountCreationForm(AdminUserCreationForm):
    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username__iexact=username).exists():
            raise self.instance.unique_error_message(User, ('username',))
        return username


class UserAddForm(AccountCreationForm):
    class Meta(AdminUserCreationForm.Meta):
        model = User
        fields = ('username',)


class DoctorAddForm(AccountCreationForm):
    class Meta(AdminUserCreationForm.Meta):
        model = Doctor
        fields = (
            'username', 'first_name', 'last_name', 'email',
            'license_number', 'phone', 'specialties',
        )
        labels = {
            'license_number': "Numéro d'inscription",
            'phone': 'Téléphone',
            'specialties': 'Spécialités',
        }


class PatientAddForm(AccountCreationForm):
    class Meta(AdminUserCreationForm.Meta):
        model = Patient
        fields = (
            'username', 'first_name', 'last_name', 'email',
            'national_id', 'phone', 'birth_date',
        )
        labels = {
            'national_id': 'Numéro de CIN',
            'phone': 'Téléphone',
            'birth_date': 'Date de naissance',
        }


class SpecialtyAddForm(forms.ModelForm):
    class Meta:
        model = Specialty
        fields = ('name',)
        labels = {'name': 'Nom de la spécialité'}
