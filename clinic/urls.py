from django.contrib import admin  # муну кошуу керек
from django.urls import path, include
from django.views.generic import RedirectView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('doctors/', include('doctors.urls')),
    path('accounts/', include('accounts.urls')),
    path('branches/', include('branches.urls')),
    path('patients/', include('patients.urls')),
    path('', RedirectView.as_view(url='/patients/calendar/', permanent=True)),  # башкы баракты календарьге багыттайт
]
