from django.shortcuts import render
from .forms import ContactoTiendaForm, RegistroClienteForm
from .forms import contactoForm, RegistroClienteForm
from .models import Categoria, Producto
from .services import registrar_contacto_tienda #importando funsión 


def dashboard(request):
    resumen = {
        "total_productos": Producto.objects.count(),
        "en_oferta": Producto.objects.filter(en_oferta=True).count(),
        "categorias": Categoria.objects.count(),
        "sucursales": 5,
    }
    return render(request, "productos/dashboard.html", {"resumen": resumen})


def lista_productos(request):
    categoria_id = request.GET.get("categoria")
    categorias = Categoria.objects.all()
    productos = Producto.objects.select_related("categoria").order_by("nombre")

    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)

    return render(
        request,
        "productos/lista_productos.html",
        {
            "productos": productos,
            "categorias": categorias,
            "categoria_seleccionada": categoria_id,
        },
    )


def contacto_tienda(request):
    enviado = False
    datos_enviados = None

    if request.method == "POST":
        form = contactoForm(request.POST) #ContactoTiendaForm
        if form.is_valid():
            datos = form.cleaned_data
            registrar_contacto_tienda(datos)
            datos_enviados = datos
            enviado = True
            form = contactoForm() #ContactoTiendaForm
    else:
        form = contactoForm() #ContactoTiendaForm

    return render(
        request,
        "productos/contacto.html",
        {"form": form, "enviado": enviado, "datos_enviados": datos_enviados},
    )

def registro_cliente(request):
    enviado = False
    cliente_registrado = None

    if request.method == "POST":
        form = RegistroClienteForm(request.POST)
        if form.is_valid():
            cliente_registrado = form.cleaned_data
            enviado = True
            form = RegistroClienteForm()
    else:
        form = RegistroClienteForm()

    return render(
        request,
        "productos/registro_cliente.html",
        {
            "form": form,
            "enviado": enviado,
            "cliente_registrado": cliente_registrado,
        },
    )