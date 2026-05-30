import re
import html as html_lib

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors


def limpiar_html(texto):
    texto = re.sub(r"<br\s*/?>", "<br/>", texto)
    texto = re.sub(r"<(?!/?(b|i|u|br)\b)[^>]+>", "", texto)
    texto = html_lib.unescape(texto)
    return texto.strip()


def extraer_tablas(html_content):
    tablas = []

    tablas_html = re.findall(r"<table[^>]*>(.*?)</table>", html_content, re.DOTALL)

    for tabla_html in tablas_html:
        filas = re.findall(r"<tr[^>]*>(.*?)</tr>", tabla_html, re.DOTALL)
        datos_tabla = []

        for fila in filas:
            celdas = re.findall(r"<td[^>]*>(.*?)</td>", fila, re.DOTALL)
            datos_fila = [limpiar_html(celda) for celda in celdas]
            datos_tabla.append(datos_fila)

        if datos_tabla:
            tablas.append(datos_tabla)

    return tablas


def generar_pdf(html_content, output_file):
    doc = SimpleDocTemplate(output_file, pagesize=letter)
    estilos = getSampleStyleSheet()
    elementos = []

    patron = r"<(h1|h2|p|li)[^>]*>(.*?)</\1>"

    for etiqueta, contenido in re.findall(patron, html_content, re.DOTALL):
        contenido = limpiar_html(contenido)

        if not contenido:
            continue

        if etiqueta == "h1":
            estilo = estilos["Title"]
        elif etiqueta == "h2":
            estilo = estilos["Heading2"]
        elif etiqueta == "li":
            contenido = f"• {contenido}"
            estilo = estilos["Normal"]
        else:
            estilo = estilos["Normal"]

        elementos.append(Paragraph(contenido, estilo))
        elementos.append(Spacer(1, 12))

    tablas = extraer_tablas(html_content)

    for datos_tabla in tablas:
        tabla = Table(datos_tabla)

        tabla.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("PADDING", (0, 0), (-1, -1), 6),
        ]))

        elementos.append(Spacer(1, 12))
        elementos.append(tabla)
        elementos.append(Spacer(1, 12))

    doc.build(elementos)

    return output_file