# Generated from c:/Users/angelica2/Desktop/docscript/grammar/DocScript.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,25,200,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,1,0,5,0,46,8,0,10,0,12,0,49,9,0,1,0,1,0,1,1,1,1,1,
        1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3,1,69,8,1,
        1,2,1,2,5,2,73,8,2,10,2,12,2,76,9,2,1,2,1,2,1,3,1,3,5,3,82,8,3,10,
        3,12,3,85,9,3,1,3,1,3,1,4,1,4,5,4,91,8,4,10,4,12,4,94,9,4,1,4,1,
        4,1,5,1,5,5,5,100,8,5,10,5,12,5,103,9,5,1,5,1,5,1,6,1,6,5,6,109,
        8,6,10,6,12,6,112,9,6,1,6,1,6,1,7,1,7,5,7,118,8,7,10,7,12,7,121,
        9,7,1,7,1,7,1,8,1,8,5,8,127,8,8,10,8,12,8,130,9,8,1,8,1,8,1,9,1,
        9,5,9,136,8,9,10,9,12,9,139,9,9,1,9,1,9,1,10,1,10,4,10,145,8,10,
        11,10,12,10,146,1,10,1,10,1,11,1,11,1,11,1,12,1,12,1,12,1,13,1,13,
        1,14,1,14,1,15,1,15,5,15,163,8,15,10,15,12,15,166,9,15,1,16,1,16,
        5,16,170,8,16,10,16,12,16,173,9,16,1,16,1,16,1,17,1,17,1,17,1,18,
        1,18,4,18,182,8,18,11,18,12,18,183,1,18,1,18,1,19,1,19,4,19,190,
        8,19,11,19,12,19,191,1,20,1,20,1,20,1,20,1,21,1,21,1,21,0,0,22,0,
        2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,0,1,3,
        0,18,18,21,22,24,24,206,0,47,1,0,0,0,2,68,1,0,0,0,4,70,1,0,0,0,6,
        79,1,0,0,0,8,88,1,0,0,0,10,97,1,0,0,0,12,106,1,0,0,0,14,115,1,0,
        0,0,16,124,1,0,0,0,18,133,1,0,0,0,20,142,1,0,0,0,22,150,1,0,0,0,
        24,153,1,0,0,0,26,156,1,0,0,0,28,158,1,0,0,0,30,160,1,0,0,0,32,167,
        1,0,0,0,34,176,1,0,0,0,36,179,1,0,0,0,38,187,1,0,0,0,40,193,1,0,
        0,0,42,197,1,0,0,0,44,46,3,2,1,0,45,44,1,0,0,0,46,49,1,0,0,0,47,
        45,1,0,0,0,47,48,1,0,0,0,48,50,1,0,0,0,49,47,1,0,0,0,50,51,5,0,0,
        1,51,1,1,0,0,0,52,69,3,4,2,0,53,69,3,6,3,0,54,69,3,8,4,0,55,69,3,
        10,5,0,56,69,3,12,6,0,57,69,3,14,7,0,58,69,3,16,8,0,59,69,3,18,9,
        0,60,69,3,20,10,0,61,69,3,24,12,0,62,69,3,26,13,0,63,69,3,28,14,
        0,64,69,3,30,15,0,65,69,3,32,16,0,66,69,3,34,17,0,67,69,3,36,18,
        0,68,52,1,0,0,0,68,53,1,0,0,0,68,54,1,0,0,0,68,55,1,0,0,0,68,56,
        1,0,0,0,68,57,1,0,0,0,68,58,1,0,0,0,68,59,1,0,0,0,68,60,1,0,0,0,
        68,61,1,0,0,0,68,62,1,0,0,0,68,63,1,0,0,0,68,64,1,0,0,0,68,65,1,
        0,0,0,68,66,1,0,0,0,68,67,1,0,0,0,69,3,1,0,0,0,70,74,5,2,0,0,71,
        73,3,40,20,0,72,71,1,0,0,0,73,76,1,0,0,0,74,72,1,0,0,0,74,75,1,0,
        0,0,75,77,1,0,0,0,76,74,1,0,0,0,77,78,5,23,0,0,78,5,1,0,0,0,79,83,
        5,3,0,0,80,82,3,40,20,0,81,80,1,0,0,0,82,85,1,0,0,0,83,81,1,0,0,
        0,83,84,1,0,0,0,84,86,1,0,0,0,85,83,1,0,0,0,86,87,5,23,0,0,87,7,
        1,0,0,0,88,92,5,4,0,0,89,91,3,40,20,0,90,89,1,0,0,0,91,94,1,0,0,
        0,92,90,1,0,0,0,92,93,1,0,0,0,93,95,1,0,0,0,94,92,1,0,0,0,95,96,
        5,23,0,0,96,9,1,0,0,0,97,101,5,5,0,0,98,100,3,40,20,0,99,98,1,0,
        0,0,100,103,1,0,0,0,101,99,1,0,0,0,101,102,1,0,0,0,102,104,1,0,0,
        0,103,101,1,0,0,0,104,105,5,23,0,0,105,11,1,0,0,0,106,110,5,6,0,
        0,107,109,3,40,20,0,108,107,1,0,0,0,109,112,1,0,0,0,110,108,1,0,
        0,0,110,111,1,0,0,0,111,113,1,0,0,0,112,110,1,0,0,0,113,114,5,23,
        0,0,114,13,1,0,0,0,115,119,5,7,0,0,116,118,3,40,20,0,117,116,1,0,
        0,0,118,121,1,0,0,0,119,117,1,0,0,0,119,120,1,0,0,0,120,122,1,0,
        0,0,121,119,1,0,0,0,122,123,5,23,0,0,123,15,1,0,0,0,124,128,5,8,
        0,0,125,127,3,40,20,0,126,125,1,0,0,0,127,130,1,0,0,0,128,126,1,
        0,0,0,128,129,1,0,0,0,129,131,1,0,0,0,130,128,1,0,0,0,131,132,5,
        23,0,0,132,17,1,0,0,0,133,137,5,9,0,0,134,136,3,40,20,0,135,134,
        1,0,0,0,136,139,1,0,0,0,137,135,1,0,0,0,137,138,1,0,0,0,138,140,
        1,0,0,0,139,137,1,0,0,0,140,141,5,23,0,0,141,19,1,0,0,0,142,144,
        5,10,0,0,143,145,3,22,11,0,144,143,1,0,0,0,145,146,1,0,0,0,146,144,
        1,0,0,0,146,147,1,0,0,0,147,148,1,0,0,0,148,149,5,12,0,0,149,21,
        1,0,0,0,150,151,5,11,0,0,151,152,5,23,0,0,152,23,1,0,0,0,153,154,
        5,13,0,0,154,155,5,23,0,0,155,25,1,0,0,0,156,157,5,14,0,0,157,27,
        1,0,0,0,158,159,5,15,0,0,159,29,1,0,0,0,160,164,5,16,0,0,161,163,
        3,40,20,0,162,161,1,0,0,0,163,166,1,0,0,0,164,162,1,0,0,0,164,165,
        1,0,0,0,165,31,1,0,0,0,166,164,1,0,0,0,167,171,5,17,0,0,168,170,
        3,40,20,0,169,168,1,0,0,0,170,173,1,0,0,0,171,169,1,0,0,0,171,172,
        1,0,0,0,172,174,1,0,0,0,173,171,1,0,0,0,174,175,5,23,0,0,175,33,
        1,0,0,0,176,177,5,18,0,0,177,178,5,23,0,0,178,35,1,0,0,0,179,181,
        5,19,0,0,180,182,3,38,19,0,181,180,1,0,0,0,182,183,1,0,0,0,183,181,
        1,0,0,0,183,184,1,0,0,0,184,185,1,0,0,0,185,186,5,12,0,0,186,37,
        1,0,0,0,187,189,5,20,0,0,188,190,5,23,0,0,189,188,1,0,0,0,190,191,
        1,0,0,0,191,189,1,0,0,0,191,192,1,0,0,0,192,39,1,0,0,0,193,194,3,
        42,21,0,194,195,5,1,0,0,195,196,5,23,0,0,196,41,1,0,0,0,197,198,
        7,0,0,0,198,43,1,0,0,0,15,47,68,74,83,92,101,110,119,128,137,146,
        164,171,183,191
    ]

class DocScriptParser ( Parser ):

    grammarFileName = "DocScript.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'='", "'titulo'", "'autor'", "'h1'", 
                     "'h2'", "'p'", "'negrita'", "'cursiva'", "'subrayado'", 
                     "'lista'", "'item'", "'fin'", "'centrado'", "'linea'", 
                     "'salto'", "'imagen'", "'enlace'", "'fondo'", "'tabla'", 
                     "'fila'", "'color'", "'tamano'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "TITULO", "AUTOR", "H1", 
                      "H2", "P", "NEGRITA", "CURSIVA", "SUBRAYADO", "LISTA", 
                      "ITEM", "FIN", "CENTRADO", "LINEA", "SALTO", "IMAGEN", 
                      "ENLACE", "FONDO", "TABLA", "FILA", "COLOR", "TAMANO", 
                      "TEXTO", "ID", "WS" ]

    RULE_documento = 0
    RULE_instruccion = 1
    RULE_tituloIns = 2
    RULE_autorIns = 3
    RULE_h1Ins = 4
    RULE_h2Ins = 5
    RULE_parrafoIns = 6
    RULE_negritaIns = 7
    RULE_cursivaIns = 8
    RULE_subrayadoIns = 9
    RULE_listaIns = 10
    RULE_itemIns = 11
    RULE_centradoIns = 12
    RULE_lineaIns = 13
    RULE_saltoIns = 14
    RULE_imagenIns = 15
    RULE_enlaceIns = 16
    RULE_fondoIns = 17
    RULE_tablaIns = 18
    RULE_filaIns = 19
    RULE_atributo = 20
    RULE_nombreAtributo = 21

    ruleNames =  [ "documento", "instruccion", "tituloIns", "autorIns", 
                   "h1Ins", "h2Ins", "parrafoIns", "negritaIns", "cursivaIns", 
                   "subrayadoIns", "listaIns", "itemIns", "centradoIns", 
                   "lineaIns", "saltoIns", "imagenIns", "enlaceIns", "fondoIns", 
                   "tablaIns", "filaIns", "atributo", "nombreAtributo" ]

    EOF = Token.EOF
    T__0=1
    TITULO=2
    AUTOR=3
    H1=4
    H2=5
    P=6
    NEGRITA=7
    CURSIVA=8
    SUBRAYADO=9
    LISTA=10
    ITEM=11
    FIN=12
    CENTRADO=13
    LINEA=14
    SALTO=15
    IMAGEN=16
    ENLACE=17
    FONDO=18
    TABLA=19
    FILA=20
    COLOR=21
    TAMANO=22
    TEXTO=23
    ID=24
    WS=25

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class DocumentoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(DocScriptParser.EOF, 0)

        def instruccion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.InstruccionContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.InstruccionContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_documento

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDocumento" ):
                listener.enterDocumento(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDocumento" ):
                listener.exitDocumento(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDocumento" ):
                return visitor.visitDocumento(self)
            else:
                return visitor.visitChildren(self)




    def documento(self):

        localctx = DocScriptParser.DocumentoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_documento)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 47
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 1042428) != 0):
                self.state = 44
                self.instruccion()
                self.state = 49
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 50
            self.match(DocScriptParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstruccionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def tituloIns(self):
            return self.getTypedRuleContext(DocScriptParser.TituloInsContext,0)


        def autorIns(self):
            return self.getTypedRuleContext(DocScriptParser.AutorInsContext,0)


        def h1Ins(self):
            return self.getTypedRuleContext(DocScriptParser.H1InsContext,0)


        def h2Ins(self):
            return self.getTypedRuleContext(DocScriptParser.H2InsContext,0)


        def parrafoIns(self):
            return self.getTypedRuleContext(DocScriptParser.ParrafoInsContext,0)


        def negritaIns(self):
            return self.getTypedRuleContext(DocScriptParser.NegritaInsContext,0)


        def cursivaIns(self):
            return self.getTypedRuleContext(DocScriptParser.CursivaInsContext,0)


        def subrayadoIns(self):
            return self.getTypedRuleContext(DocScriptParser.SubrayadoInsContext,0)


        def listaIns(self):
            return self.getTypedRuleContext(DocScriptParser.ListaInsContext,0)


        def centradoIns(self):
            return self.getTypedRuleContext(DocScriptParser.CentradoInsContext,0)


        def lineaIns(self):
            return self.getTypedRuleContext(DocScriptParser.LineaInsContext,0)


        def saltoIns(self):
            return self.getTypedRuleContext(DocScriptParser.SaltoInsContext,0)


        def imagenIns(self):
            return self.getTypedRuleContext(DocScriptParser.ImagenInsContext,0)


        def enlaceIns(self):
            return self.getTypedRuleContext(DocScriptParser.EnlaceInsContext,0)


        def fondoIns(self):
            return self.getTypedRuleContext(DocScriptParser.FondoInsContext,0)


        def tablaIns(self):
            return self.getTypedRuleContext(DocScriptParser.TablaInsContext,0)


        def getRuleIndex(self):
            return DocScriptParser.RULE_instruccion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInstruccion" ):
                listener.enterInstruccion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInstruccion" ):
                listener.exitInstruccion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstruccion" ):
                return visitor.visitInstruccion(self)
            else:
                return visitor.visitChildren(self)




    def instruccion(self):

        localctx = DocScriptParser.InstruccionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_instruccion)
        try:
            self.state = 68
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [2]:
                self.enterOuterAlt(localctx, 1)
                self.state = 52
                self.tituloIns()
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 2)
                self.state = 53
                self.autorIns()
                pass
            elif token in [4]:
                self.enterOuterAlt(localctx, 3)
                self.state = 54
                self.h1Ins()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 4)
                self.state = 55
                self.h2Ins()
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 5)
                self.state = 56
                self.parrafoIns()
                pass
            elif token in [7]:
                self.enterOuterAlt(localctx, 6)
                self.state = 57
                self.negritaIns()
                pass
            elif token in [8]:
                self.enterOuterAlt(localctx, 7)
                self.state = 58
                self.cursivaIns()
                pass
            elif token in [9]:
                self.enterOuterAlt(localctx, 8)
                self.state = 59
                self.subrayadoIns()
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 9)
                self.state = 60
                self.listaIns()
                pass
            elif token in [13]:
                self.enterOuterAlt(localctx, 10)
                self.state = 61
                self.centradoIns()
                pass
            elif token in [14]:
                self.enterOuterAlt(localctx, 11)
                self.state = 62
                self.lineaIns()
                pass
            elif token in [15]:
                self.enterOuterAlt(localctx, 12)
                self.state = 63
                self.saltoIns()
                pass
            elif token in [16]:
                self.enterOuterAlt(localctx, 13)
                self.state = 64
                self.imagenIns()
                pass
            elif token in [17]:
                self.enterOuterAlt(localctx, 14)
                self.state = 65
                self.enlaceIns()
                pass
            elif token in [18]:
                self.enterOuterAlt(localctx, 15)
                self.state = 66
                self.fondoIns()
                pass
            elif token in [19]:
                self.enterOuterAlt(localctx, 16)
                self.state = 67
                self.tablaIns()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TituloInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def TITULO(self):
            return self.getToken(DocScriptParser.TITULO, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.AtributoContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.AtributoContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_tituloIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTituloIns" ):
                listener.enterTituloIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTituloIns" ):
                listener.exitTituloIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTituloIns" ):
                return visitor.visitTituloIns(self)
            else:
                return visitor.visitChildren(self)




    def tituloIns(self):

        localctx = DocScriptParser.TituloInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_tituloIns)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 70
            self.match(DocScriptParser.TITULO)
            self.state = 74
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 23330816) != 0):
                self.state = 71
                self.atributo()
                self.state = 76
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 77
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AutorInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def AUTOR(self):
            return self.getToken(DocScriptParser.AUTOR, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.AtributoContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.AtributoContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_autorIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAutorIns" ):
                listener.enterAutorIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAutorIns" ):
                listener.exitAutorIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAutorIns" ):
                return visitor.visitAutorIns(self)
            else:
                return visitor.visitChildren(self)




    def autorIns(self):

        localctx = DocScriptParser.AutorInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_autorIns)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 79
            self.match(DocScriptParser.AUTOR)
            self.state = 83
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 23330816) != 0):
                self.state = 80
                self.atributo()
                self.state = 85
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 86
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class H1InsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def H1(self):
            return self.getToken(DocScriptParser.H1, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.AtributoContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.AtributoContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_h1Ins

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterH1Ins" ):
                listener.enterH1Ins(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitH1Ins" ):
                listener.exitH1Ins(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitH1Ins" ):
                return visitor.visitH1Ins(self)
            else:
                return visitor.visitChildren(self)




    def h1Ins(self):

        localctx = DocScriptParser.H1InsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_h1Ins)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 88
            self.match(DocScriptParser.H1)
            self.state = 92
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 23330816) != 0):
                self.state = 89
                self.atributo()
                self.state = 94
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 95
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class H2InsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def H2(self):
            return self.getToken(DocScriptParser.H2, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.AtributoContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.AtributoContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_h2Ins

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterH2Ins" ):
                listener.enterH2Ins(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitH2Ins" ):
                listener.exitH2Ins(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitH2Ins" ):
                return visitor.visitH2Ins(self)
            else:
                return visitor.visitChildren(self)




    def h2Ins(self):

        localctx = DocScriptParser.H2InsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_h2Ins)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 97
            self.match(DocScriptParser.H2)
            self.state = 101
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 23330816) != 0):
                self.state = 98
                self.atributo()
                self.state = 103
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 104
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParrafoInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def P(self):
            return self.getToken(DocScriptParser.P, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.AtributoContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.AtributoContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_parrafoIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParrafoIns" ):
                listener.enterParrafoIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParrafoIns" ):
                listener.exitParrafoIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParrafoIns" ):
                return visitor.visitParrafoIns(self)
            else:
                return visitor.visitChildren(self)




    def parrafoIns(self):

        localctx = DocScriptParser.ParrafoInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_parrafoIns)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 106
            self.match(DocScriptParser.P)
            self.state = 110
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 23330816) != 0):
                self.state = 107
                self.atributo()
                self.state = 112
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 113
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NegritaInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NEGRITA(self):
            return self.getToken(DocScriptParser.NEGRITA, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.AtributoContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.AtributoContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_negritaIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNegritaIns" ):
                listener.enterNegritaIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNegritaIns" ):
                listener.exitNegritaIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNegritaIns" ):
                return visitor.visitNegritaIns(self)
            else:
                return visitor.visitChildren(self)




    def negritaIns(self):

        localctx = DocScriptParser.NegritaInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_negritaIns)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 115
            self.match(DocScriptParser.NEGRITA)
            self.state = 119
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 23330816) != 0):
                self.state = 116
                self.atributo()
                self.state = 121
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 122
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CursivaInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CURSIVA(self):
            return self.getToken(DocScriptParser.CURSIVA, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.AtributoContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.AtributoContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_cursivaIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCursivaIns" ):
                listener.enterCursivaIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCursivaIns" ):
                listener.exitCursivaIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCursivaIns" ):
                return visitor.visitCursivaIns(self)
            else:
                return visitor.visitChildren(self)




    def cursivaIns(self):

        localctx = DocScriptParser.CursivaInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_cursivaIns)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 124
            self.match(DocScriptParser.CURSIVA)
            self.state = 128
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 23330816) != 0):
                self.state = 125
                self.atributo()
                self.state = 130
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 131
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SubrayadoInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SUBRAYADO(self):
            return self.getToken(DocScriptParser.SUBRAYADO, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.AtributoContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.AtributoContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_subrayadoIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSubrayadoIns" ):
                listener.enterSubrayadoIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSubrayadoIns" ):
                listener.exitSubrayadoIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSubrayadoIns" ):
                return visitor.visitSubrayadoIns(self)
            else:
                return visitor.visitChildren(self)




    def subrayadoIns(self):

        localctx = DocScriptParser.SubrayadoInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_subrayadoIns)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 133
            self.match(DocScriptParser.SUBRAYADO)
            self.state = 137
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 23330816) != 0):
                self.state = 134
                self.atributo()
                self.state = 139
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 140
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ListaInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LISTA(self):
            return self.getToken(DocScriptParser.LISTA, 0)

        def FIN(self):
            return self.getToken(DocScriptParser.FIN, 0)

        def itemIns(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.ItemInsContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.ItemInsContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_listaIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterListaIns" ):
                listener.enterListaIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitListaIns" ):
                listener.exitListaIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitListaIns" ):
                return visitor.visitListaIns(self)
            else:
                return visitor.visitChildren(self)




    def listaIns(self):

        localctx = DocScriptParser.ListaInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_listaIns)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 142
            self.match(DocScriptParser.LISTA)
            self.state = 144 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 143
                self.itemIns()
                self.state = 146 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==11):
                    break

            self.state = 148
            self.match(DocScriptParser.FIN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ItemInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ITEM(self):
            return self.getToken(DocScriptParser.ITEM, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def getRuleIndex(self):
            return DocScriptParser.RULE_itemIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterItemIns" ):
                listener.enterItemIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitItemIns" ):
                listener.exitItemIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitItemIns" ):
                return visitor.visitItemIns(self)
            else:
                return visitor.visitChildren(self)




    def itemIns(self):

        localctx = DocScriptParser.ItemInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_itemIns)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 150
            self.match(DocScriptParser.ITEM)
            self.state = 151
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CentradoInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CENTRADO(self):
            return self.getToken(DocScriptParser.CENTRADO, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def getRuleIndex(self):
            return DocScriptParser.RULE_centradoIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCentradoIns" ):
                listener.enterCentradoIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCentradoIns" ):
                listener.exitCentradoIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCentradoIns" ):
                return visitor.visitCentradoIns(self)
            else:
                return visitor.visitChildren(self)




    def centradoIns(self):

        localctx = DocScriptParser.CentradoInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_centradoIns)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 153
            self.match(DocScriptParser.CENTRADO)
            self.state = 154
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LineaInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LINEA(self):
            return self.getToken(DocScriptParser.LINEA, 0)

        def getRuleIndex(self):
            return DocScriptParser.RULE_lineaIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLineaIns" ):
                listener.enterLineaIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLineaIns" ):
                listener.exitLineaIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLineaIns" ):
                return visitor.visitLineaIns(self)
            else:
                return visitor.visitChildren(self)




    def lineaIns(self):

        localctx = DocScriptParser.LineaInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_lineaIns)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 156
            self.match(DocScriptParser.LINEA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SaltoInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SALTO(self):
            return self.getToken(DocScriptParser.SALTO, 0)

        def getRuleIndex(self):
            return DocScriptParser.RULE_saltoIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSaltoIns" ):
                listener.enterSaltoIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSaltoIns" ):
                listener.exitSaltoIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSaltoIns" ):
                return visitor.visitSaltoIns(self)
            else:
                return visitor.visitChildren(self)




    def saltoIns(self):

        localctx = DocScriptParser.SaltoInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_saltoIns)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 158
            self.match(DocScriptParser.SALTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ImagenInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IMAGEN(self):
            return self.getToken(DocScriptParser.IMAGEN, 0)

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.AtributoContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.AtributoContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_imagenIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterImagenIns" ):
                listener.enterImagenIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitImagenIns" ):
                listener.exitImagenIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitImagenIns" ):
                return visitor.visitImagenIns(self)
            else:
                return visitor.visitChildren(self)




    def imagenIns(self):

        localctx = DocScriptParser.ImagenInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_imagenIns)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 160
            self.match(DocScriptParser.IMAGEN)
            self.state = 164
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,11,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 161
                    self.atributo() 
                self.state = 166
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,11,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EnlaceInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ENLACE(self):
            return self.getToken(DocScriptParser.ENLACE, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.AtributoContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.AtributoContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_enlaceIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEnlaceIns" ):
                listener.enterEnlaceIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEnlaceIns" ):
                listener.exitEnlaceIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEnlaceIns" ):
                return visitor.visitEnlaceIns(self)
            else:
                return visitor.visitChildren(self)




    def enlaceIns(self):

        localctx = DocScriptParser.EnlaceInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_enlaceIns)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 167
            self.match(DocScriptParser.ENLACE)
            self.state = 171
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 23330816) != 0):
                self.state = 168
                self.atributo()
                self.state = 173
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 174
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FondoInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FONDO(self):
            return self.getToken(DocScriptParser.FONDO, 0)

        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def getRuleIndex(self):
            return DocScriptParser.RULE_fondoIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFondoIns" ):
                listener.enterFondoIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFondoIns" ):
                listener.exitFondoIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFondoIns" ):
                return visitor.visitFondoIns(self)
            else:
                return visitor.visitChildren(self)




    def fondoIns(self):

        localctx = DocScriptParser.FondoInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_fondoIns)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 176
            self.match(DocScriptParser.FONDO)
            self.state = 177
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TablaInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def TABLA(self):
            return self.getToken(DocScriptParser.TABLA, 0)

        def FIN(self):
            return self.getToken(DocScriptParser.FIN, 0)

        def filaIns(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(DocScriptParser.FilaInsContext)
            else:
                return self.getTypedRuleContext(DocScriptParser.FilaInsContext,i)


        def getRuleIndex(self):
            return DocScriptParser.RULE_tablaIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTablaIns" ):
                listener.enterTablaIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTablaIns" ):
                listener.exitTablaIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTablaIns" ):
                return visitor.visitTablaIns(self)
            else:
                return visitor.visitChildren(self)




    def tablaIns(self):

        localctx = DocScriptParser.TablaInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_tablaIns)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 179
            self.match(DocScriptParser.TABLA)
            self.state = 181 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 180
                self.filaIns()
                self.state = 183 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==20):
                    break

            self.state = 185
            self.match(DocScriptParser.FIN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FilaInsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FILA(self):
            return self.getToken(DocScriptParser.FILA, 0)

        def TEXTO(self, i:int=None):
            if i is None:
                return self.getTokens(DocScriptParser.TEXTO)
            else:
                return self.getToken(DocScriptParser.TEXTO, i)

        def getRuleIndex(self):
            return DocScriptParser.RULE_filaIns

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFilaIns" ):
                listener.enterFilaIns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFilaIns" ):
                listener.exitFilaIns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFilaIns" ):
                return visitor.visitFilaIns(self)
            else:
                return visitor.visitChildren(self)




    def filaIns(self):

        localctx = DocScriptParser.FilaInsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_filaIns)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 187
            self.match(DocScriptParser.FILA)
            self.state = 189 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 188
                self.match(DocScriptParser.TEXTO)
                self.state = 191 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==23):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AtributoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def nombreAtributo(self):
            return self.getTypedRuleContext(DocScriptParser.NombreAtributoContext,0)


        def TEXTO(self):
            return self.getToken(DocScriptParser.TEXTO, 0)

        def getRuleIndex(self):
            return DocScriptParser.RULE_atributo

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAtributo" ):
                listener.enterAtributo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAtributo" ):
                listener.exitAtributo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtributo" ):
                return visitor.visitAtributo(self)
            else:
                return visitor.visitChildren(self)




    def atributo(self):

        localctx = DocScriptParser.AtributoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_atributo)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 193
            self.nombreAtributo()
            self.state = 194
            self.match(DocScriptParser.T__0)
            self.state = 195
            self.match(DocScriptParser.TEXTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NombreAtributoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(DocScriptParser.ID, 0)

        def COLOR(self):
            return self.getToken(DocScriptParser.COLOR, 0)

        def TAMANO(self):
            return self.getToken(DocScriptParser.TAMANO, 0)

        def FONDO(self):
            return self.getToken(DocScriptParser.FONDO, 0)

        def getRuleIndex(self):
            return DocScriptParser.RULE_nombreAtributo

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNombreAtributo" ):
                listener.enterNombreAtributo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNombreAtributo" ):
                listener.exitNombreAtributo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNombreAtributo" ):
                return visitor.visitNombreAtributo(self)
            else:
                return visitor.visitChildren(self)




    def nombreAtributo(self):

        localctx = DocScriptParser.NombreAtributoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_nombreAtributo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 197
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 23330816) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





