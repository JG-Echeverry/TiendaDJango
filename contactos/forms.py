from django import forms
#from .models import contactos
from .models import Contacto

class contactoForm(forms.ModelForm):
    class Meta:
        model = Contacto
        fields = ["nombre", "correo", "telefono", "asunto", "mensaje"]
        wigets = {
            "nombre": forms.TextInput(attrs={"class":"form-control"}),
            "correo": forms.EmailInput(attrs={"class":"form-control"}),
            "telefono": forms.TextInput(attrs={"class":"form-control"}),
            "asunto": forms.TextInput(attrs={"class":"form-control"}),
            "mensaje": forms.Textarea(attrs={"class":"form-control", "rows":4})
        }