# ============================================================
# Laboratorio de Bisección - Sesión 02
# Proyecto: EcoCity Manager
# Rama: sesion02-biseccion
# ============================================================

class AnalizadorMatematico:
    """
    Abstracción del algoritmo de bisección.
    Recibe cualquier función matemática y encuentra su raíz.
    Esto se llama 'Inyección de Dependencias': el analizador
    no le importa QUÉ función resuelve, solo CÓMO resolverla.
    """

    def __init__(self, funcion, tolerancia=1e-5):
        self.f = funcion          # La función matemática inyectada
        self.tol = tolerancia     # Epsilon: margen de error aceptable

    def encontrar_raiz(self, a, b):
        """Implementa el algoritmo de bisección paso a paso."""

        # 1. Validación: los extremos deben tener signos opuestos (Teorema de Bolzano)
        if self.f(a) * self.f(b) >= 0:
            print("❌ Error: Los signos en los extremos deben ser opuestos.")
            print("   Elige un intervalo que contenga la raíz.")
            return None

        # 2. Proceso iterativo: dividir y vencer
        intentos = 0
        while (b - a) / 2 > self.tol:
            intentos += 1
            punto_medio = (a + b) / 2

            print(f"   Iteración {intentos:>3}: intervalo [{a:.6f}, {b:.6f}] → medio = {punto_medio:.6f}")

            # Si el punto medio ES la raíz exacta, terminamos
            if self.f(punto_medio) == 0:
                break

            # Decidimos hacia qué lado ajustamos el intervalo
            if self.f(a) * self.f(punto_medio) < 0:
                b = punto_medio   # La raíz está en la mitad izquierda
            else:
                a = punto_medio   # La raíz está en la mitad derecha

        print(f"\n✅ Convergencia lograda en {intentos} iteraciones.")
        return (a + b) / 2


# ============================================================
# PRUEBAS DE CAMPO
# ============================================================
if __name__ == "__main__":

    print("=" * 55)
    print("🔬 LABORATORIO DE BISECCIÓN - ECO-CITY MANAGER")
    print("=" * 55)

    # --- PRUEBA 1: Raíz cuadrada de 25 (esperamos 5.0) ---
    print("\n📌 PRUEBA 1: ¿Dónde x² - 25 = 0?  → Esperamos ≈ 5.0\n")
    funcion_1 = lambda x: x**2 - 25
    analizador_1 = AnalizadorMatematico(funcion_1)
    resultado_1 = analizador_1.encontrar_raiz(0, 10)
    print(f"📍 Raíz aproximada: {resultado_1}")

    print("\n" + "=" * 55)

    # --- PRUEBA 2: Raíz cuadrada de 10000 (esperamos 100.0) ---
    print("\n📌 PRUEBA 2: ¿Dónde x² - 10000 = 0?  → Esperamos ≈ 100.0\n")
    funcion_2 = lambda x: x**2 - 10000
    analizador_2 = AnalizadorMatematico(funcion_2)
    resultado_2 = analizador_2.encontrar_raiz(0, 200)
    print(f"📍 Raíz aproximada: {resultado_2}")

    print("\n" + "=" * 55)
    print("\n💡 REFLEXIÓN: Suma de uno en uno llegaría en 10,000 pasos.")
    print(f"   La bisección lo resolvió en muchos menos. Eso es eficiencia.\n")