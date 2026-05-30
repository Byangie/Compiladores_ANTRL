import re


def optimizar_html(html):
    # Quitar líneas vacías
    html = "\n".join(
        linea.strip()
        for linea in html.splitlines()
        if linea.strip()
    )

    # Quitar espacios entre etiquetas
    html = re.sub(r">\s+<", "><", html)

    # Reducir espacios múltiples
    html = re.sub(r"\s{2,}", " ", html)

    return html