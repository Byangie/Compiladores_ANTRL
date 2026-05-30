from antlr4.error.ErrorListener import ErrorListener


class SyntaxErrorListener(ErrorListener):

    def __init__(self):
        super().__init__()
        self.errores = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errores.append(
            f"Error sintáctico en línea {line}, columna {column}: {msg}"
        )