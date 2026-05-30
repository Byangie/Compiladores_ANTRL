
# DocScript

DocScript es un DSL (Domain Specific Language) desarrollado con ANTLR4 y Python para la generación automática de documentos HTML.

El proyecto implementa las principales fases de un compilador:

- Análisis léxico
- Análisis sintáctico
- Análisis semántico
- Optimización
- Generación de código HTML

Además, incluye:

- Interfaz de línea de comandos (CLI)
- Interfaz web con FastAPI
- Vista previa en tiempo real
- Descarga automática de HTML generado

---

# Objetivo del proyecto

El objetivo de DocScript es permitir la creación de documentos HTML utilizando una sintaxis más sencilla y amigable que HTML tradicional.

## Ejemplo DocScript

```txt
titulo color="blue" "Hola Mundo"

p "Este documento fue generado con DocScript."
````

## HTML generado

```html
<h1 style="color:blue">Hola Mundo</h1>

<p>Este documento fue generado con DocScript.</p>
```

---

# Características principales

* Lenguaje DSL propio
* Gramática definida con ANTLR4
* Lexer y Parser automáticos
* Implementación del patrón Visitor
* Generación automática de HTML
* Validaciones semánticas
* Sistema de optimización HTML
* Interfaz web moderna con FastAPI
* Editor visual con numeración de líneas
* Descarga de documentos HTML
* Proyecto instalable mediante pip

---

# Tecnologías utilizadas

* Python 3.10+
* ANTLR4
* FastAPI
* HTML5
* CSS3
* JavaScript
* Uvicorn

---

# Arquitectura del proyecto

```txt
DocScript
│
├── Lexer
├── Parser
├── Árbol Sintáctico
├── Semantic Analyzer
├── HTML Generator
├── Optimizer
└── HTML Final
```

---

# Flujo del compilador

```txt
Archivo .ds
    ↓
ANTLR Lexer
    ↓
ANTLR Parser
    ↓
Árbol Sintáctico
    ↓
SemanticAnalyzer
    ↓
HTMLGenerator
    ↓
Optimizer (opcional)
    ↓
Documento HTML Final
```

---

# Instalación

## 1. Clonar el repositorio

```bash
git clone https://github.com/usuario/docscript.git
```

---

## 2. Entrar al proyecto

```bash
cd docscript
```

---

## 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 4. Generar archivos ANTLR

```bash
java -jar antlr-4.13.2-complete.jar grammar/DocScript.g4 -Dlanguage=Python3 -visitor -o docscript/antlr_generated
```

---

## 5. Instalar el proyecto como comando global

```bash
pip install -e .
```

---

# Uso desde CLI

## Compilar un archivo

```bash
docscript examples/ejemplo.ds -o output/salida.html
```

---

## Compilar y abrir automáticamente

```bash
docscript examples/ejemplo.ds -o output/salida.html --open
```

---

## Compilar con optimización

```bash
docscript examples/ejemplo.ds -o output/salida.html --optimize
```

---

# Uso de la interfaz web

## Ejecutar servidor

```bash
uvicorn docscript.web_app:app --reload
```

Luego abrir:

```txt
http://127.0.0.1:8000
```

Características:

* Editor DocScript
* Vista previa HTML
* Consola de errores
* Descarga automática
* Numeración de líneas

---

# Ejemplos incluidos

La carpeta `examples/` contiene distintos ejemplos del lenguaje:

```txt
examples/
│
├── ejemplo.ds
├── ejemplo2.ds
├── ejemplo3.ds
└── ejemplo_error.ds
```

---

# Estructura del proyecto

```txt
docscript/
│
├── grammar/
│   └── DocScript.g4
│
├── docscript/
│   ├── antlr_generated/
│   ├── static/
│   │   └── style.css
│   ├── cli.py
│   ├── compiler.py
│   ├── generator.py
│   ├── semantic.py
│   ├── optimizer.py
│   ├── web_app.py
│   └── web_templates.py
│
├── examples/
├── output/
├── README.md
├── requirements.txt
└── pyproject.toml
```

---

# Análisis Semántico

DocScript implementa validaciones semánticas como:

* Documento obligatorio con título
* Validación de atributos
* Alineaciones válidas
* Tamaños numéricos
* Imagen obligatoria con `src`
* Enlaces obligatorios con `url`
* Restricción de un único fondo

## Ejemplo de error

```txt
Error semántico en línea 5:
alineacion 'diagonal' no válida.
```

---

# Optimización HTML

El proyecto incluye un optimizador que:

* Elimina líneas vacías
* Reduce espacios innecesarios
* Compacta etiquetas HTML

## Uso

```bash
docscript archivo.ds -o salida.html --optimize
```

---

# Interfaz Web

La interfaz web fue desarrollada con FastAPI e incluye:

* Editor visual
* Numeración de líneas
* Vista previa en iframe
* Consola de compilación
* Descarga HTML
* Estilos modernos con CSS

---

# Patrón Visitor

El proyecto utiliza el patrón Visitor generado automáticamente por ANTLR para recorrer el árbol sintáctico y transformar instrucciones DocScript en HTML equivalente.

## Ejemplo

```txt
h1 color="red" "Hola"
```

↓

```html
<h1 style="color:red">Hola</h1>
```

---

# Integrantes

* Angélica Mejía
* Josue Ramirez
* Josseline Galeano
* Jonathan Dionicio
* Katherine Portillo
* Ariatna Berganza

---

# Estado del proyecto

Proyecto funcional y completo.

Incluye:

* CLI
* Compilador
* DSL
* FastAPI
* Interfaz web
* Optimización
* Análisis semántico
* Generación HTML


