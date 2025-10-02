# run_tests.py – Pruebas automáticas flexibles para principiantes
import sys, subprocess, re

PY = sys.executable

def run_case(inputs):
    """Ejecuta ejercicios.py con entradas simuladas y devuelve stdout como str."""
    p = subprocess.run([PY, "ejercicios.py"],
                       input=inputs, text=True,
                       capture_output=True, timeout=8)
    return p.stdout

def contains_keywords(text, *keywords_any):
    """True si text contiene al menos una palabra de cada grupo (case-insensitive)."""
    t = text.lower()
    return all(any(k.lower() in t for k in group) for group in keywords_any)

def find_line_with(prefix, text):
    for line in text.splitlines():
        if line.strip().startswith(prefix):
            return line.strip()
    return None

def extract_number_from(text):
    m = re.search(r'(-?\d+(?:[.,]\d+)?)', text)
    if not m:
        return None
    num = m.group(1).replace(',', '.')
    try:
        return float(num)
    except:
        return None

def approx_equal(a, b, tol=1e-2):
    return abs(a - b) <= tol

def test_all():
    # Entradas simuladas (en este orden): numero -> edad -> precio
    stdout = run_case("7\\n20\\n150\\n")

    # 1) PRESENTACIÓN
    line = find_line_with("PRESENTACIÓN:", stdout)
    assert line is not None, "Debe imprimir una línea que comience con 'PRESENTACIÓN:'"
    assert re.search(r'\\d+', line), "La línea de PRESENTACIÓN debe incluir la edad en números."

    # 2) par/impar
    assert contains_keywords(stdout, ("par", "impar")), "Debes indicar si el número es par o impar."

    # 3) mayor/menor
    assert contains_keywords(stdout, ("mayor", "menor")), "Debes indicar si la persona es mayor o menor de edad."

    # 4) Precio final (descuento 10% si > 100). Para 150 => 135.0
    esper = 150 * 0.9
    found = None
    for line in stdout.splitlines():
        if "precio final" in line.lower():
            found = line
            break
    assert found is not None, "Debes imprimir una línea que contenga 'Precio final'."
    valor = extract_number_from(found)
    assert valor is not None, "En 'Precio final' debe aparecer un número."
    assert approx_equal(valor, esper), f"Precio final esperado {esper}, pero se encontró {valor}."

    print("✅ Todas las pruebas PASARON. ¡Buen trabajo!")

if __name__ == "__main__":
    try:
        test_all()
    except AssertionError as e:
        print("❌ Prueba fallida:", e)
        sys.exit(1)
