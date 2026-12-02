# ==========================================================
# Universidad Estatal a Distancia (UNED)
# Curso: 71555 - Programación Básica con Python
# Actividad: Caso de estudio 2
# Estudiante: Saudy Larín Brenes
# Fecha: 01/12/2026
#
# Descripción:
# Programa que permite registrar vuelos de una compañía
# de aviación, calcular el costo del combustible y generar
# un reporte en formato PDF de los vuelos registrados.
# ==========================================================

# Importación de la librería para generar archivos PDF
from fpdf import FPDF

# ==========================================================
# DEFINICIÓN DE LA CLASE VUELO
# ==========================================================

class Vuelo:
    """
    Clase que permite almacenar la información de un vuelo
    y calcular el costo del combustible según su kilometraje.
    """

    def __init__(self, numero, origen, destino,
                 compania, aeronave, kilometraje):
        """
        Constructor de la clase Vuelo.
        Inicializa los atributos de cada objeto.
        """

        self.numero = numero
        self.origen = origen
        self.destino = destino
        self.compania = compania
        self.aeronave = aeronave
        self.kilometraje = kilometraje

    def calcularCombustible(self):
        """
        Calcula y retorna el costo del combustible en colones.

        Por cada 100 kilómetros se consumen 1200 litros
        de combustible, con un costo de 326 colones por litro.
        """

        # Cálculo de la cantidad de litros consumidos
        litros = (self.kilometraje / 100) * 1200

        # Cálculo del costo total del combustible
        costo = litros * 326

        return costo

# ==========================================================
# LISTA DE VUELOS
# ==========================================================

# Lista inicialmente vacía que permite almacenar
# los objetos de la clase Vuelo de manera dinámica.

listaVuelos = []

# ==========================================================
# FUNCIÓN PARA REGISTRAR VUELOS
# ==========================================================

def agregarVuelo():
    """
    Solicita al usuario la información del vuelo,
    crea un objeto de la clase Vuelo y lo agrega a la lista.
    """

    print("\n--- REGISTRO DE VUELOS ---")

    # Solicitud de los datos del vuelo
    numero = input("Número de vuelo: ")
    origen = input("Ciudad origen: ")
    destino = input("Ciudad destino: ")
    compania = input("Compañía aérea: ")
    aeronave = input("Tipo de aeronave: ")

    # Validación del kilometraje ingresado por el usuario
    while True:

        try:
            kilometraje = float(input("Kilometraje: "))

            # Se verifica que el kilometraje sea positivo
            if kilometraje > 0:
                break

            print("El kilometraje debe ser mayor que cero.")

        except ValueError:

            # Control de errores al ingresar datos no numéricos
            print("Debe ingresar un valor numérico.")

    # Creación de un nuevo objeto de la clase Vuelo
    nuevoVuelo = Vuelo(numero, origen, destino,
                       compania, aeronave, kilometraje)

    # Se agrega el objeto creado a la lista de vuelos
    listaVuelos.append(nuevoVuelo)

    # Confirmación del registro
    print("\nVuelo registrado correctamente.")

# ==========================================================
# FUNCIÓN PARA EXPORTAR LOS VUELOS A PDF
# ==========================================================

def exportarPDF():
    """
    Recorre la lista de vuelos registrados y genera
    un archivo PDF con la información de cada vuelo,
    incluyendo el costo del combustible.
    """

    # Se verifica que existan vuelos registrados
    if len(listaVuelos) == 0:

        print("\nNo hay vuelos registrados.")
        return

    # Creación del objeto PDF
    pdf = FPDF()

    # Configuración del salto automático de página
    pdf.set_auto_page_break(auto=True, margin=15)

    # Se agrega una página al documento
    pdf.add_page()

    # Configuración de la fuente del título
    pdf.set_font("Helvetica", "B", 16)

    # Se agrega el título centrado
    pdf.cell(0, 10, "Reporte de vuelos",
             new_x="LMARGIN", new_y="NEXT", align="C")

    # Espacio entre el título y los registros
    pdf.ln(5)

    # Se recorre la totalidad de los vuelos registrados
    for vuelo in listaVuelos:

        # Encabezado con el número de vuelo
        pdf.set_font("Helvetica", "B", 12)

        pdf.cell(0, 8, f"Vuelo: {vuelo.numero}",
                 new_x="LMARGIN", new_y="NEXT")

        # Configuración de la fuente de los datos
        pdf.set_font("Helvetica", size=11)

        # Se obtiene la información de cada objeto.
        # También se llama al método calcularCombustible()
        # para obtener el costo correspondiente al vuelo.

        informacion = (
            f"Ciudad origen: {vuelo.origen}\n"
            f"Ciudad destino: {vuelo.destino}\n"
            f"Compañía aérea: {vuelo.compania}\n"
            f"Tipo de aeronave: {vuelo.aeronave}\n"
            f"Kilometraje: {vuelo.kilometraje:,.2f} km\n"
            f"Costo de combustible: "
            f"CRC {vuelo.calcularCombustible():,.2f}"
        )

        # Se escribe la información del vuelo en el PDF
        pdf.multi_cell(0, 7, informacion,
                       new_x="LMARGIN", new_y="NEXT")

        # Se agrega un espacio entre cada registro
        pdf.ln(5)

    # Se guarda el archivo PDF generado
    pdf.output("ReporteVuelos.pdf")

    # Confirmación de la exportación
    print("\nReporte PDF generado correctamente.")

# ==========================================================
# MENÚ PRINCIPAL DEL PROGRAMA
# ==========================================================

# Inicialización de la variable que almacena
# la opción seleccionada por el usuario.

opcionSeleccionada = 0

# El menú se mantiene activo hasta seleccionar la opción 3
while opcionSeleccionada != 3:

    # Se muestran las opciones disponibles
    print("\n--- SISTEMA DE REGISTRO DE VUELOS ---")
    print("1. Registrar vuelo")
    print("2. Exportar a PDF")
    print("3. Salir")

    try:

        # Se solicita la opción al usuario
        opcionSeleccionada = int(
            input("\nIndique su opción: ")
        )

        # Opción 1: registrar un nuevo vuelo
        if opcionSeleccionada == 1:
            agregarVuelo()

        # Opción 2: generar el reporte en PDF
        elif opcionSeleccionada == 2:
            exportarPDF()

        # Opción 3: finalizar el programa
        elif opcionSeleccionada == 3:
            print("Gracias por usar el sistema.")

        # Validación de opciones fuera del menú
        else:
            print("Opción no válida.")

    except ValueError:

        # Control de errores cuando el usuario
        # ingresa un valor que no es un número entero.
        print("Valor no válido.")

# ==========================================================
# FIN DEL PROGRAMA
# ==========================================================
