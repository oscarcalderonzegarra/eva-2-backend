from django import forms
from .models import ArticuloVehiculo

class ArticuloForm(forms.ModelForm):
    class Meta:
        model = ArticuloVehiculo
        fields = ['nombre', 'descripcion', 'precio']
