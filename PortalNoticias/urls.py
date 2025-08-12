
from django.contrib import admin # type: ignore
from django.urls import path, include # type: ignore
from . import views

from django.conf import settings # type: ignore
from django.conf.urls.static import static # type: ignore


urlpatterns = [
    path('admin/', admin.site.urls),
    #path('', views.home, name='path_home'),
   # path('Nosotros', views.nosotros, name='nosotros'),
    #path('Noticias/', include('noticias.urls')),
    path('', include('noticias.urls')),
    path('Usuarios/',include('usuarios.urls')),
    path('Comentarios/',include('comentarios.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
