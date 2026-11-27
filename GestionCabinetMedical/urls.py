from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView


admin.site.site_header = 'Gestion des rendez-vous du cabinet médical'
admin.site.site_title = 'GestionCabinetMedical'

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='admin:index'), name='home'),
    path('admin/', admin.site.urls),
]
