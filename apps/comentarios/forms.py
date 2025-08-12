from django import forms # type: ignore
from .models import Comentario


class FormularioModificarComentario(forms.ModelForm):

    class Meta:
        model = Comentario
        fields = ('texto',)