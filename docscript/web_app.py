import os
import tempfile
import html
import webbrowser
import threading

from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles

from docscript.compiler import compile_file
from docscript.web_templates import render_page


app = FastAPI(title="DocScript Web")

app.mount(
    "/static",
    StaticFiles(directory="docscript/static"),
    name="static"
)

ultimo_html_path = None
ultimo_ds_path = None
ultimo_pdf_path = None

ya_abrio_navegador = False


@app.on_event("startup")
def abrir_navegador():

    global ya_abrio_navegador

    if not ya_abrio_navegador:

        ya_abrio_navegador = True

        threading.Timer(
            1.0,
            lambda: webbrowser.open("http://127.0.0.1:8000")
        ).start()


@app.get("/", response_class=HTMLResponse)
def home():

    return render_page(
        codigo="",
        mensaje="Esperando compilación..."
    )


@app.post("/compile", response_class=HTMLResponse)
def compile_docscript(codigo: str = Form(...)):

    global ultimo_html_path
    global ultimo_ds_path
    global ultimo_pdf_path

    try:

        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".ds",
            delete=False,
            encoding="utf-8"
        ) as temp_input:

            temp_input.write(codigo)
            input_path = temp_input.name

        output_path = input_path.replace(".ds", ".html")

        compile_file(input_path, output_path, optimize=False)

        with open(output_path, "r", encoding="utf-8") as file:
            html_generado = file.read()

        ultimo_ds_path = input_path
        ultimo_html_path = output_path
        ultimo_pdf_path = input_path.replace(".ds", ".pdf")

        resultado = f"""
        <iframe srcdoc="{html.escape(html_generado)}"></iframe>
        """

        mensaje = """
<div class="success-console">
Compilación exitosa.
</div>
"""

        boton_descarga = """
<a class="btn btn-green" href="/download">
    Descargar HTML
</a>

<a class="btn btn-purple" href="/download-pdf">
    Descargar PDF
</a>
"""

        return render_page(
            codigo=codigo,
            resultado=resultado,
            mensaje=mensaje,
            boton_descarga=boton_descarga
        )

    except Exception as e:

        mensaje = f"""
        <div class="error-console">
        {html.escape(str(e))}
        </div>
        """

        return render_page(
            codigo=codigo,
            resultado="<iframe></iframe>",
            mensaje=mensaje
        )


@app.get("/download")
def download_html():

    if ultimo_html_path and os.path.exists(ultimo_html_path):

        return FileResponse(
            ultimo_html_path,
            media_type="text/html",
            filename="documento_docscript.html"
        )

    return HTMLResponse(
        "<h1>No hay documento generado.</h1>"
    )


@app.get("/download-pdf")
def download_pdf():

    if ultimo_ds_path and os.path.exists(ultimo_ds_path):

        pdf_path = ultimo_pdf_path

        compile_file(
            ultimo_ds_path,
            pdf_path,
            optimize=False
        )

        return FileResponse(
            pdf_path,
            media_type="application/pdf",
            filename="documento_docscript.pdf"
        )

    return HTMLResponse(
        "<h1>No hay documento generado.</h1>"
    )