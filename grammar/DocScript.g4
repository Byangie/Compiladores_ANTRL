grammar DocScript;

documento: instruccion* EOF;

instruccion: tituloIns| autorIns| h1Ins| h2Ins| parrafoIns| negritaIns| cursivaIns| subrayadoIns| listaIns
| centradoIns| lineaIns| saltoIns| imagenIns| enlaceIns| fondoIns| tablaIns;

tituloIns    : TITULO atributo* TEXTO;
autorIns     : AUTOR atributo* TEXTO;
h1Ins        : H1 atributo* TEXTO;
h2Ins        : H2 atributo* TEXTO;
parrafoIns   : P atributo* TEXTO;
negritaIns   : NEGRITA atributo* TEXTO;
cursivaIns   : CURSIVA atributo* TEXTO;
subrayadoIns : SUBRAYADO atributo* TEXTO;

listaIns: LISTA itemIns+ FIN;

itemIns: ITEM TEXTO;

centradoIns: CENTRADO TEXTO;

lineaIns: LINEA;

saltoIns: SALTO;

imagenIns: IMAGEN atributo*;

enlaceIns: ENLACE atributo* TEXTO;

fondoIns: FONDO TEXTO;

tablaIns: TABLA filaIns+ FIN;

filaIns: FILA TEXTO+;

atributo: nombreAtributo '=' TEXTO;

nombreAtributo: ID| COLOR| TAMANO| FONDO;

TITULO    : 'titulo';
AUTOR     : 'autor';
H1        : 'h1';
H2        : 'h2';
P         : 'p';
NEGRITA   : 'negrita';
CURSIVA   : 'cursiva';
SUBRAYADO : 'subrayado';
LISTA     : 'lista';
ITEM      : 'item';
FIN       : 'fin';
CENTRADO  : 'centrado';
LINEA     : 'linea';
SALTO     : 'salto';
IMAGEN    : 'imagen';
ENLACE    : 'enlace';
FONDO     : 'fondo';
TABLA     : 'tabla';
FILA      : 'fila';
COLOR     : 'color';
TAMANO    : 'tamano';

TEXTO: '"' (~["])* '"';

ID: [a-zA-Z_][a-zA-Z0-9_]*;

WS: [ \t\r\n]+ -> skip;