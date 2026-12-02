# Registro de vuelos con Python

Proyecto académico de Programación Básica con Python de la UNED, desarrollado por Saudy Larín Brenes. Permite registrar vuelos, calcular el costo del combustible y generar reportes PDF. Incluye comentarios y documentación en español.

## Funcionalidades

- Registro de número de vuelo, origen, destino, compañía, aeronave y kilometraje.
- Almacenamiento de varios vuelos durante la ejecución.
- Validación de kilometraje numérico y mayor que cero.
- Cálculo de combustible: 1200 litros por cada 100 km, a CRC 326 por litro.
- Exportación de los vuelos a `ReporteVuelos.pdf`.

## Instalación y ejecución

Requiere Python 3 y la biblioteca fpdf2. Descarga el proyecto y abre una terminal en su carpeta:

```bash
python -m pip install -r requirements.txt
python CasoEstudio2.py
```

En Windows puedes utilizar `py` en lugar de `python`. Si utilizas PyCharm, instala la biblioteca en el mismo entorno de Python seleccionado para ejecutar el programa.

## Uso

1. Selecciona `1` para registrar un vuelo.
2. Repite la opción para agregar más vuelos.
3. Selecciona `2` para generar el PDF.
4. Selecciona `3` para salir.

El PDF se guarda en la carpeta de trabajo desde la que se ejecuta el programa. Cada exportación reemplaza el reporte anterior. Los vuelos se mantienen en memoria y no se conservan al cerrar el programa.

## Ejemplo

Para un vuelo de 1000 km, el consumo es de 12000 litros y el costo es de **CRC 3,912,000.00**.

## Validación

Se comprobó la sintaxis, el registro de dos vuelos, los cálculos y el rechazo de kilometrajes no numéricos, cero y negativos. También se ejecutó el programa en PyCharm y se confirmó la generación del PDF con dos vuelos.

## Alcance

Ejercicio educativo de programación orientada a objetos, listas, funciones, ciclos y manejo de excepciones. Las tarifas corresponden al ejercicio académico. La fuente estándar del PDF admite caracteres latinos comunes; otros alfabetos pueden requerir una fuente Unicode.
