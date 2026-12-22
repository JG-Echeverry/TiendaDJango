from django.shortcuts import get_object_or_404, redirect, render
from .forms import contactoForm
from .models import Contacto


# CREATE
def crear_contacto(request):
    if request.method == "POST":
        form = contactoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("lista_contactos")
    else:
        form = contactoForm()
    return render(
        request,
        "contactos/form_contacto.html",
        {"form": form, "titulo": "Nuevo Contacto"},  # Etiqueta
    )


# READ
def lista_contactos(request):
    contactos = Contacto.objects.order_by("-creado_en")
    return render(request, "contactos/lista_contactos.html", {"contactos": contactos})


# UPDATE
def actualizar_contacto(request, pk):
    contacto = get_object_or_404(Contacto, pk=pk)
    if request.method == "POST":
        form = contactoForm(request.POST, instance=contacto)
        if form.is_valid():
            form.save()
            return redirect("lista_contactos")
    else:
        form = contactoForm(instance=contacto)
    return render(
        request,
        "contactos/form_contacto.html",
        {"form": form, "titulo": "Actualizar contacto"},  # ETIQUETA
    )


# DELETE
def eliminar_contacto(request, pk):
    contacto = get_object_or_404(Contacto, pk=pk)
    if request.method == "POST":
        contacto.delete()
        return redirect("lista_contactos")
    return render(request, "contactos/eliminar_contacto.html", {"contacto": contacto})