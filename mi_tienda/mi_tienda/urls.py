from django.contrib import admin
from django.urls import path, include  # <-- IMPORTAR include AQUÍ

urlpatterns = [
    path('admin/', admin.site.urls),
    path('productos/', include('productos.urls', namespace='productos')),
]

