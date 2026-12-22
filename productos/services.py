from django.db import transaction
from contactos.models import Contacto
from .models import Producto

@transaction.atomic
def registrar_contacto_tienda(datos: dict) -> Contacto:
    return Contacto.objects.create(
        nombre=datos["nombre"],
        correo=datos["correo"],
        telefono=datos.get("telefono", ""),
        asunto=datos.get("producto_interes") or "Consulta desde tienda",
        mensaje=datos["mensaje"],
    )


@transaction.atomic
def actualizar_oferta_por_categoria(categoria_id: int, en_oferta: bool) -> int:
    return Producto.objects.filter(categoria_id=categoria_id).update(
        en_oferta=en_oferta
    )
