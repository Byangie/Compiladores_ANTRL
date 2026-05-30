from antlr4 import *

from docscript.antlr_generated.DocScriptLexer import DocScriptLexer
from docscript.antlr_generated.DocScriptParser import DocScriptParser

from docscript.generator import HTMLGenerator
from docscript.semantic import SemanticAnalyzer
from docscript.optimizer import optimizar_html
from docscript.pdf_generator import generar_pdf
from docscript.syntax_error import SyntaxErrorListener


def compile_file(input_file, output_file, optimize=False):

    # Leer archivo de entrada
    input_stream = FileStream(
        input_file,
        encoding="utf-8"
    )

    # Lexer: convierte texto en tokens
    lexer = DocScriptLexer(input_stream)

    lexer_error_listener = SyntaxErrorListener()
    lexer.removeErrorListeners()
    lexer.addErrorListener(lexer_error_listener)

    token_stream = CommonTokenStream(lexer)

    # Parser: revisa si los tokens cumplen la gramática
    parser = DocScriptParser(token_stream)

    parser_error_listener = SyntaxErrorListener()
    parser.removeErrorListeners()
    parser.addErrorListener(parser_error_listener)

    tree = parser.documento()

    # Revisar errores sintácticos
    errores_sintacticos = (
        lexer_error_listener.errores +
        parser_error_listener.errores
    )

    if errores_sintacticos:
        for error in errores_sintacticos:
            print(error)

        raise Exception("\n".join(errores_sintacticos))

    # Análisis semántico
    semantic = SemanticAnalyzer()
    semantic.visit(tree)

    errores = semantic.validar_final()

    if errores:
        for error in errores:
            print(error)

        raise Exception("\n".join(errores))

    # Generación de HTML
    generator = HTMLGenerator()
    generator.visit(tree)

    html_final = f"""
<!DOCTYPE html>
<html>

<head>
    <meta charset="UTF-8">

    <title>DocScript</title>

    <style>

        body {{
            background-color: {generator.fondo};
            font-family: Arial, Helvetica, sans-serif;
            margin: 0;
            padding: 40px;
        }}

        .documento {{
            background-color: white;
            max-width: 900px;
            margin: auto;
            padding: 50px;
            border-radius: 12px;
            box-shadow: 0 4px 18px rgba(0, 0, 0, 0.15);
        }}

        h1 {{
            margin-top: 20px;
        }}

        h2 {{
            margin-top: 30px;
            color: #222;
        }}

        p {{
            line-height: 1.6;
            font-size: 16px;
        }}

        ul {{
            line-height: 1.6;
        }}

        table {{
            border-collapse: collapse;
            margin-top: 15px;
            margin-bottom: 20px;
            width: 100%;
        }}

        td {{
            border: 1px solid #444;
            padding: 8px;
        }}

        img {{
            max-width: 100%;
            margin-top: 15px;
            margin-bottom: 15px;
        }}

        a {{
            color: #0b63ce;
            font-weight: bold;
        }}

        hr {{
            margin: 30px 0;
        }}

    </style>
</head>

<body>

    <div class="documento">
        {generator.html}
    </div>

</body>

</html>
"""

    # Optimización opcional
    if optimize:
        html_final = optimizar_html(html_final)

    # Generar PDF o HTML
    if output_file.endswith(".pdf"):

        generar_pdf(
            html_final,
            output_file
        )

    else:

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(html_final)

    return output_file