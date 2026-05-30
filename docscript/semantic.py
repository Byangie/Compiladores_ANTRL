from docscript.antlr_generated.DocScriptVisitor import DocScriptVisitor


class SemanticAnalyzer(DocScriptVisitor):

    def __init__(self):
        self.errores = []
        self.tiene_titulo = False
        self.fondo_definido = False

    def agregar_error(self, ctx, mensaje):
        linea = ctx.start.line
        columna = ctx.start.column
        self.errores.append(
            f"Error semántico en línea {linea}, columna {columna}: {mensaje}"
        )

    def visitTituloIns(self, ctx):
        self.tiene_titulo = True
        self.validar_atributos(ctx)

    def visitAutorIns(self, ctx):
        self.validar_atributos(ctx)

    def visitH1Ins(self, ctx):
        self.validar_atributos(ctx)

    def visitH2Ins(self, ctx):
        self.validar_atributos(ctx)

    def visitParrafoIns(self, ctx):
        self.validar_atributos(ctx)

    def visitNegritaIns(self, ctx):
        self.validar_atributos(ctx)

    def visitCursivaIns(self, ctx):
        self.validar_atributos(ctx)

    def visitSubrayadoIns(self, ctx):
        self.validar_atributos(ctx)

    def visitImagenIns(self, ctx):
        atributos = self.obtener_atributos(ctx)

        if "src" not in atributos:
            self.agregar_error(
                ctx,
                "la imagen debe tener atributo src."
            )

        self.validar_atributos(ctx)

    def visitEnlaceIns(self, ctx):
        atributos = self.obtener_atributos(ctx)

        if "url" not in atributos:
            self.agregar_error(
                ctx,
                "el enlace debe tener atributo url."
            )

        self.validar_atributos(ctx)

    def visitFondoIns(self, ctx):
        if self.fondo_definido:
            self.agregar_error(
                ctx,
                "solo se permite un fondo."
            )

        self.fondo_definido = True

    def validar_atributos(self, ctx):
        atributos = self.obtener_atributos(ctx)

        if "alineacion" in atributos:
            alineacion = atributos["alineacion"]
            permitidos = ["left", "center", "right", "justify"]

            if alineacion not in permitidos:
                self.agregar_error(
                    ctx,
                    f"alineacion '{alineacion}' no válida. Valores permitidos: left, center, right, justify."
                )

        if "tamano" in atributos:
            tamano = atributos["tamano"]

            if not tamano.isdigit():
                self.agregar_error(
                    ctx,
                    f"tamano '{tamano}' no es numérico."
                )

    def obtener_atributos(self, ctx):
        atributos = {}

        for atributo in ctx.atributo():
            nombre = atributo.nombreAtributo().getText()
            valor = atributo.TEXTO().getText().replace('"', '')
            atributos[nombre] = valor

        return atributos

    def validar_final(self):
        if not self.tiene_titulo:
            self.errores.append(
                "Error semántico: el documento debe tener titulo."
            )

        return self.errores