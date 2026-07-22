"""
URL configuration for MiProyecto project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from MiProyecto.views import bienvenida, bienvenidaverde
from MiProyecto.views import categoriaEdad, fecha
from MiProyecto.views import contenidoHtml
from MiProyecto.views import miPrimeraPlantilla, plantillaParametros
from MiProyecto.views import pagina_home, pagina_login, pagina_about, pagina_contacto, pagina_register



urlpatterns = [
    path('', pagina_home, name='inicio'),  # esta es la raíz
    path('admin/', admin.site.urls),
    path('bienvenida/', bienvenida),
    path('bienvenida123/', bienvenidaverde),
    path('edad/<int:edad>', categoriaEdad),
    path('fecha/', fecha),
    path('contenido/<nombre>/<int:edad>', contenidoHtml),
    path('miPrimeraPlantilla/', miPrimeraPlantilla),
    path('plantillaParametros/', plantillaParametros),
    path('login/', pagina_login),
    path('acerca-de/', pagina_about, name='acerca-de'),
    path('contacto/', pagina_contacto),
    path('register/', pagina_register, name='register'), 
    ]
