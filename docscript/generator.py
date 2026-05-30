from docscript.antlr_generated.DocScriptVisitor import DocScriptVisitor


class HTMLGenerator(DocScriptVisitor):

    def __init__(self):
        self.html = ""
        self.fondo = "white"

    def obtener_texto(self, texto_token):
        return texto_token.getText().replace('"', '').replace('\n', '<br>')

    def obtener_ultimo_texto(self, ctx):
        textos = ctx.TEXTO()

        if isinstance(textos, list):
            return self.obtener_texto(textos[-1])

        return self.obtener_texto(textos)

    def obtener_atributos(self, ctx):
        atributos = {}

        for atributo in ctx.atributo():
            nombre = atributo.nombreAtributo().getText()
            valor = self.obtener_texto(atributo.TEXTO())
            atributos[nombre] = valor

        return atributos

    def crear_estilo(self, atributos):
        estilos = []

        if "color" in atributos:
            estilos.append(f"color:{atributos['color']}")

        if "tamano" in atributos:
            estilos.append(f"font-size:{atributos['tamano']}px")

        if "fuente" in atributos:
            estilos.append(f"font-family:{atributos['fuente']}")

        if "alineacion" in atributos:
            estilos.append(f"text-align:{atributos['alineacion']}")

        if "fondo" in atributos:
            estilos.append(f"background-color:{atributos['fondo']}")

        return "; ".join(estilos)

    def visitTituloIns(self, ctx):
        texto = self.obtener_ultimo_texto(ctx)
        atributos = self.obtener_atributos(ctx)
        estilo = self.crear_estilo(atributos)

        self.html += f"""
        <div style="text-align:center; margin-bottom:30px;">
            <h1 style="{estilo}">{texto}</h1>
        </div>
        """

    def visitAutorIns(self, ctx):
        texto = self.obtener_ultimo_texto(ctx)
        atributos = self.obtener_atributos(ctx)
        estilo = self.crear_estilo(atributos)

        self.html += f"<p style='{estilo}'><b>Autor:</b> {texto}</p>\n"

    def visitH1Ins(self, ctx):
        texto = self.obtener_ultimo_texto(ctx)
        atributos = self.obtener_atributos(ctx)
        estilo = self.crear_estilo(atributos)

        self.html += f"<h1 style='{estilo}'>{texto}</h1>\n"

    def visitH2Ins(self, ctx):
        texto = self.obtener_ultimo_texto(ctx)
        atributos = self.obtener_atributos(ctx)
        estilo = self.crear_estilo(atributos)

        self.html += f"<h2 style='{estilo}'>{texto}</h2>\n"

    def visitParrafoIns(self, ctx):
        texto = self.obtener_ultimo_texto(ctx)
        atributos = self.obtener_atributos(ctx)
        estilo = self.crear_estilo(atributos)

        self.html += f"<p style='{estilo}'>{texto}</p>\n"

    def visitNegritaIns(self, ctx):
        texto = self.obtener_ultimo_texto(ctx)
        atributos = self.obtener_atributos(ctx)
        estilo = self.crear_estilo(atributos)

        self.html += f"<p style='{estilo}'><b>{texto}</b></p>\n"

    def visitCursivaIns(self, ctx):
        texto = self.obtener_ultimo_texto(ctx)
        atributos = self.obtener_atributos(ctx)
        estilo = self.crear_estilo(atributos)

        self.html += f"<p style='{estilo}'><i>{texto}</i></p>\n"

    def visitSubrayadoIns(self, ctx):
        texto = self.obtener_ultimo_texto(ctx)
        atributos = self.obtener_atributos(ctx)
        estilo = self.crear_estilo(atributos)

        self.html += f"<p style='{estilo}'><u>{texto}</u></p>\n"

    def visitListaIns(self, ctx):
        self.html += "<ul>\n"

        for item in ctx.itemIns():
            texto = self.obtener_texto(item.TEXTO())
            self.html += f"  <li>{texto}</li>\n"

        self.html += "</ul>\n"

    def visitCentradoIns(self, ctx):
        texto = self.obtener_texto(ctx.TEXTO())

        self.html += f"""
        <div style="text-align:center;">
            <p>{texto}</p>
        </div>
        """

    def visitLineaIns(self, ctx):
        self.html += "<hr>\n"

    def visitSaltoIns(self, ctx):
        self.html += "<br>\n"

    def visitImagenIns(self, ctx):
        atributos = self.obtener_atributos(ctx)

        src = atributos.get("src", "")
        alt = atributos.get("alt", "Imagen")
        ancho = atributos.get("ancho", "300")
        alineacion = atributos.get("alineacion", "left")
        borde = atributos.get("borde", "none")
        radio = atributos.get("radio", "0px")

        self.html += f"""
        <div style="text-align:{alineacion};">
           <img 
                src="{src}" 
                alt="{alt}" 
                width="{ancho}"
                style="
                    border:{borde};
                    border-radius:{radio};
                "
            >
        </div>
        """

    def visitEnlaceIns(self, ctx):
        texto = self.obtener_ultimo_texto(ctx)
        atributos = self.obtener_atributos(ctx)

        url = atributos.get("url", "#")

        self.html += f"""
        <a href="{url}" target="_blank">{texto}</a>
        """

    def visitFondoIns(self, ctx):
        color = self.obtener_texto(ctx.TEXTO())
        self.fondo = color

    def visitTablaIns(self, ctx):
        self.html += """
        <table border="1" cellpadding="5" cellspacing="0">
        """

        for fila in ctx.filaIns():
            self.html += "<tr>"

            for texto in fila.TEXTO():
                valor = self.obtener_texto(texto)
                self.html += f"<td>{valor}</td>"

            self.html += "</tr>"

        self.html += "</table><br>\n"