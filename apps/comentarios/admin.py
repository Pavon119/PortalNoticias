from django.contrib import admin # type: ignore

from .models import Comentario


admin.site.register(Comentario)
