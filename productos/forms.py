from django import forms
from datetime import date
from django import forms
from django.core.exceptions import ValidationError
from contactos.models import Contacto

class contactoForm(forms.ModelForm):
    class Meta:
        model = Contacto
        fields = ["nombre", "correo", "telefono", "asunto", "mensaje"]
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "correo": forms.EmailInput(attrs={"class": "form-control"}),
            "telefono": forms.TextInput(attrs={"class": "form-control"}),
            "asunto": forms.TextInput(attrs={"class": "form-control"}),
            "mensaje": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
        }

class ContactoTiendaForm(forms.Form):
    nombre = forms.CharField(label='nombre', max_length=100)
    correo = forms.EmailField(label='correo electronico')
    productoInteres = forms.CharField(label='producto interes', required=True, max_length=100)
    mensaje = forms.CharField(label='mensaje/consulta', widget=forms.Textarea)

class ContactoTiendaForm(forms.Form):
    nombre = forms.CharField(label="Tu nombre", max_length=100)
    correo = forms.EmailField(label="Correo electrónico")
    producto_interes = forms.CharField(
        label="Producto de interés", max_length=100, required=False
    )
    mensaje = forms.CharField(label="Mensaje o consulta", widget=forms.Textarea)


class RegistroClienteForm(forms.Form):
    nombre_completo = forms.CharField(
        label="Nombre Completo",
        max_length=15,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Ej. Juan Pérez",
            }
        ),
    )
    correo = forms.EmailField(
        label="Correo Electrónico",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "ejemplo@correo.com",
            }
        ),
    )
    telefono = forms.CharField(
        label="Teléfono (10 dígitos)",
        max_length=15,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Ej. 7654321098",
            }
        ),
    )
    fecha_nacimiento = forms.DateField(
        label="Fecha de Nacimiento",
        widget=forms.DateInput(
            attrs={
                "class": "form-control",
                "type": "date",
            }
        ),
    )
    edad = forms.IntegerField(
        label="Edad (Años)",
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "Ej. 25",
            }
        ),
    )
    ciudad = forms.ChoiceField(
        label="Ciudad de Envío",
        choices=[
            ("LP", "La Paz"),
            ("SC", "Santa Cruz"),
            ("CB", "Cochabamba"),
            ("OR", "Oruro"),
            ("PT", "Potosí"),
        ],
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    # 1. Validación de Teléfono (exactamente 10 dígitos numéricos)
    def clean_telefono(self):
        telefono = self.cleaned_data.get("telefono")
        # Elimina espacios o guiones para validar solo números
        numeros = "".join(filter(str.isdigit, telefono))
        if len(numeros) != 10:
            raise ValidationError(
                "El teléfono debe tener exactamente 10 dígitos numéricos."
            )
        return numeros

    # 2. Validación de Mayoría de Edad (>= 18 años)
    def clean_fecha_nacimiento(self):
        fecha_nac = self.cleaned_data.get("fecha_nacimiento")
        if fecha_nac:
            hoy = date.today()
            edad_calculada = (
                hoy.year
                - fecha_nac.year
                - ((hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day))
            )
            if edad_calculada < 18:
                raise ValidationError(
                    "Debes ser mayor de 18 años para registrarte en la tienda."
                )
        return fecha_nac

    # 3. Validación de Rango de Edad (18 a 100 años)
    def clean_edad(self):
        edad = self.cleaned_data.get("edad")
        if edad is not None:
            if edad < 18 or edad > 100:
                raise ValidationError(
                    "La edad debe estar comprendida entre 18 y 100 años."
                )
        return edad
