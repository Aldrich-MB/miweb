# Programa principal que usa las funciones del módulo conversor

import conversor

# ── Configuración del menú ──────────────────────────────────────────────
# Cada opción se define como: (etiqueta, función_que_la_ejecuta)
# Así evitamos la cadena if/elif gigante y facilitamos añadir opciones.

def _texto_a_binario():
    texto = input("Ingresa el texto: ")
    resultado = conversor.texto_a_binario(texto)
    print(f"\nBinario: {resultado}")
    print(f"   (Longitud: {len(resultado)} caracteres)")

def _binario_a_texto():
    binario = input("Ingresa el binario (separado por espacios): ")
    resultado = conversor.binario_a_texto(binario)
    print(f"\nTexto: {resultado}")

def _texto_a_hexadecimal():
    texto = input("Ingresa el texto: ")
    resultado = conversor.texto_a_hexadecimal(texto)
    print(f"\nHexadecimal: {resultado}")
    print(f"   (Longitud: {len(resultado)} caracteres)")

def _hexadecimal_a_texto():
    hex_str = input("Ingresa el hexadecimal (ej: 486F6C61): ")
    resultado = conversor.hexadecimal_a_texto(hex_str)
    print(f"\nTexto: {resultado}")

def _deteccion_automatica():
    entrada = input("Ingresa el texto o código: ")
    formato = conversor.detectar_formato(entrada)
    print(f"\nFormato detectado: {formato.upper()}")

    conversiones = {
        'binario':      lambda: conversor.binario_a_texto(entrada),
        'hexadecimal':  lambda: conversor.hexadecimal_a_texto(entrada),
    }

    if formato in conversiones:
        print(f"Traducción a texto: {conversiones[formato]()}")
    else:
        print(f"Binario: {conversor.texto_a_binario(entrada)}")
        print(f"Hexadecimal: {conversor.texto_a_hexadecimal(entrada)}")

# Mapa de opciones: clave = número de opción, valor = (descripción, acción)
OPCIONES = {
    '1': ("Texto a Binario",              _texto_a_binario),
    '2': ("Binario a Texto",              _binario_a_texto),
    '3': ("Texto a Hexadecimal",          _texto_a_hexadecimal),
    '4': ("Hexadecimal a Texto",          _hexadecimal_a_texto),
    '5': ("Detección automática de formato", _deteccion_automatica),
}


def mostrar_menu():
    """Muestra el menú de opciones de forma dinámica."""
    print("\n" + "=" * 50)
    print("  CONVERSOR TEXTO - SISTEMAS NUMÉRICOS")
    print("=" * 50)
    for clave, (descripcion, _) in OPCIONES.items():
        print(f"{clave}. {descripcion}")
    print("6. Salir")
    print("=" * 50)


def main():
    """Función principal del programa."""
    while True:
        mostrar_menu()
        opcion = input("\nElige una opción (1-6): ").strip()

        if opcion == '6':
            print("\n¡Hasta luego! Gracias por usar el conversor.")
            break

        accion = OPCIONES.get(opcion)
        if accion is None:
            print("Opción no válida. Intenta de nuevo.")
            continue

        try:
            accion[1]()  # Ejecuta la función asociada a la opción
        except Exception as e:
            print(f"Error: {e}")

        input("\nPresiona Enter para continuar...")


if __name__ == "__main__":
    main()