# Generated from c:/Users/angelica2/Desktop/docscript/grammar/DocScript.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .DocScriptParser import DocScriptParser
else:
    from DocScriptParser import DocScriptParser

# This class defines a complete generic visitor for a parse tree produced by DocScriptParser.

class DocScriptVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by DocScriptParser#documento.
    def visitDocumento(self, ctx:DocScriptParser.DocumentoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#instruccion.
    def visitInstruccion(self, ctx:DocScriptParser.InstruccionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#tituloIns.
    def visitTituloIns(self, ctx:DocScriptParser.TituloInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#autorIns.
    def visitAutorIns(self, ctx:DocScriptParser.AutorInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#h1Ins.
    def visitH1Ins(self, ctx:DocScriptParser.H1InsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#h2Ins.
    def visitH2Ins(self, ctx:DocScriptParser.H2InsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#parrafoIns.
    def visitParrafoIns(self, ctx:DocScriptParser.ParrafoInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#negritaIns.
    def visitNegritaIns(self, ctx:DocScriptParser.NegritaInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#cursivaIns.
    def visitCursivaIns(self, ctx:DocScriptParser.CursivaInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#subrayadoIns.
    def visitSubrayadoIns(self, ctx:DocScriptParser.SubrayadoInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#listaIns.
    def visitListaIns(self, ctx:DocScriptParser.ListaInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#itemIns.
    def visitItemIns(self, ctx:DocScriptParser.ItemInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#centradoIns.
    def visitCentradoIns(self, ctx:DocScriptParser.CentradoInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#lineaIns.
    def visitLineaIns(self, ctx:DocScriptParser.LineaInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#saltoIns.
    def visitSaltoIns(self, ctx:DocScriptParser.SaltoInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#imagenIns.
    def visitImagenIns(self, ctx:DocScriptParser.ImagenInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#enlaceIns.
    def visitEnlaceIns(self, ctx:DocScriptParser.EnlaceInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#fondoIns.
    def visitFondoIns(self, ctx:DocScriptParser.FondoInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#tablaIns.
    def visitTablaIns(self, ctx:DocScriptParser.TablaInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#filaIns.
    def visitFilaIns(self, ctx:DocScriptParser.FilaInsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#atributo.
    def visitAtributo(self, ctx:DocScriptParser.AtributoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by DocScriptParser#nombreAtributo.
    def visitNombreAtributo(self, ctx:DocScriptParser.NombreAtributoContext):
        return self.visitChildren(ctx)



del DocScriptParser