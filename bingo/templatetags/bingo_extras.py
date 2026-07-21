from django import template

register = template.Library()


@register.filter(name='iniciales')
def iniciales(nombre_completo, cantidad=2):
    """
    Devuelve las iniciales en mayúscula de un nombre.
    Ej: "Javier Alejandro" -> "JA"
        "Javier" -> "J"
        "" / None -> "?"
    """
    if not nombre_completo:
        return "?"

    palabras = [p for p in str(nombre_completo).strip().split() if p]
    if not palabras:
        return "?"

    letras = [p[0].upper() for p in palabras[:cantidad]]
    return "".join(letras)
