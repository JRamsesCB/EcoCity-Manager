import copy

# --- 1. ABSTRACCIÓN: El molde de nuestra ciudad ---
class Recurso:
    def __init__(self, nombre, cantidad):
        self.nombre = nombre
        self.cantidad = cantidad

def ejecutar_laboratorio():
    print("--- 🔬 LABORATORIO DE MEMORIA Y FLUJO: ECO-CITY ---\n")

    # --- 2. EXPERIMENTO: INTEGER INTERNING ---
    # Python pre-calcula números del -5 al 256 para ahorrar memoria
    num_a = 100
    num_b = 100
    num_c = 500
    num_d = 500

    print(f"[Interning] ¿Es 100 el mismo objeto físico? {num_a is num_b}")   # True
    print(f"[Interning] ¿Es 500 el mismo objeto físico? {num_c is num_d}")   # False
    print("-" * 50)

    # --- 3. CREACIÓN DEL RECURSO ORIGINAL ---
    fondos_reales = [Recurso("Fondo Municipal", 1_000_000)]

    # --- 4. EL PELIGRO: SHALLOW COPY (Copia Superficial) ---
    # Solo copia la referencia, NO el objeto en sí
    escenario_prueba_shallow = list(fondos_reales)
    escenario_prueba_shallow[0].cantidad = 0  # ⚠️ Esto también modifica el original

    print("⚠️  ALERTA: Se usó Shallow Copy en la simulación.")
    print(f"   Presupuesto REAL después del desastre : ${fondos_reales[0].cantidad}")
    print(f"   ¿Son el mismo objeto en memoria?      : {fondos_reales[0] is escenario_prueba_shallow[0]}")
    print("-" * 50)

    # Restauramos el valor original para el siguiente experimento
    fondos_reales[0].cantidad = 1_000_000

    # --- 5. LA SOLUCIÓN: DEEP COPY (Copia Profunda) ---
    # Crea un objeto completamente independiente en memoria
    escenario_prueba_deep = copy.deepcopy(fondos_reales)
    escenario_prueba_deep[0].cantidad = 0  # ✅ Esto NO afecta el original

    print("✅ ÉXITO: Se usó Deep Copy.")
    print(f"   Presupuesto REAL (blindado)  : ${fondos_reales[0].cantidad}")
    print(f"   Presupuesto SIMULADO (crisis): ${escenario_prueba_deep[0].cantidad}")
    print(f"   ¿Son objetos distintos?      : {fondos_reales[0] is not escenario_prueba_deep[0]}")
    print(f"\n   ID del objeto REAL    : {id(fondos_reales[0])}")
    print(f"   ID del objeto COPIA   : {id(escenario_prueba_deep[0])}")

if __name__ == "__main__":
    ejecutar_laboratorio()