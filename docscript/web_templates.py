HTML_PAGE = """
<!DOCTYPE html>
<html>

<head>
    <meta charset="UTF-8">

    <title>DocScript Web</title>

    <link rel="stylesheet" href="/static/style.css">
</head>

<body>

<header>
    <h1>DocScript Web</h1>

    <p>
        Editor visual para compilar documentos escritos en DocScript
    </p>
</header>

<form method="post" action="/compile">

    <div class="container">

        <div class="panel">

            <h2>Editor DocScript</h2>
            
            <div class="editor-wrapper">
                <div id="line-numbers">1</div>

                <textarea
                    id="editor"
                    name="codigo"
                    placeholder="Escribe tu código DocScript aquí..."
                    oninput="actualizarLineas()"
                    onscroll="sincronizarScroll()"
                >{codigo}</textarea>
            </div>

            <div class="buttons">

                <button type="submit">
                    Compilar
                </button>

                {boton_descarga}

            </div>

            <div class="console">
                {mensaje}
            </div>

        </div>

        <div class="panel">

            <h2>Vista previa</h2>

            {resultado}

        </div>

    </div>

</form>

<script>
    const editor = document.getElementById("editor");
    const lineNumbers = document.getElementById("line-numbers");

    function actualizarLineas() {{

        const totalLineas =
            editor.value.split(/\\r\\n|\\r|\\n/).length;

        let numeros = "";

        for (let i = 1; i <= totalLineas; i++) {{
            numeros += i + "<br>";
        }}

        lineNumbers.innerHTML = numeros;
    }}

    function sincronizarScroll() {{
        lineNumbers.scrollTop = editor.scrollTop;
    }}

    editor.addEventListener("input", actualizarLineas);

    editor.addEventListener("scroll", sincronizarScroll);

    window.addEventListener("load", actualizarLineas);

    actualizarLineas();
</script>

</body>
</html>
"""


def render_page(
    codigo="",
    resultado="",
    mensaje="",
    boton_descarga=""
):

    return HTML_PAGE.format(
        codigo=codigo,
        resultado=resultado,
        mensaje=mensaje,
        boton_descarga=boton_descarga
    )