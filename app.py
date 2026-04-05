from flask import Flask, render_template, request
from calculadora import derivar, integrar, graficar
import sympy as sp

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculadora_web():
    resultado = grafica = None
    if request.method == "POST":
        funcion_str = request.form["funcion"].strip()
        operacion = request.form["operacion"]

        # Validación: solo letras permitidas son x, e (euler), pi
        import re
        letras = set(re.findall(r'[a-zA-Z]+', funcion_str))
        permitidas = {'x', 'sin', 'cos', 'tan', 'exp', 'log', 'sqrt', 'pi', 'E'}
        no_permitidas = letras - permitidas

        if no_permitidas:
            resultado = f" No se permiten letras o variables desconocidas: {', '.join(no_permitidas)}. Solo puedes usar x como variable."
            return render_template("Calculadora.html", resultado=resultado, grafica=grafica)

        # Validación: caracteres especiales no permitidos
        if re.search(r'[^0-9x+\-*/().**, a-zA-Z]', funcion_str):
            resultado = " Contiene caracteres no permitidos. Usa solo números, x, y operadores básicos."
            return render_template("Calculadora.html", resultado=resultado, grafica=grafica)

        try:
            funcion = sp.sympify(funcion_str)

            if operacion == "derivar":
                resultado = str(derivar(funcion))
            elif operacion == "integrar":
                resultado = str(integrar(funcion))
            elif operacion == "graficar":
                grafica = graficar(funcion_str)
                resultado = f"Gráfica de f(x) = {funcion_str}"

        except Exception:
            resultado = "⚠️ Función inválida. Revisa la sintaxis, ejemplo: x**2 + 3*x + 2"

    return render_template("Calculadora.html", resultado=resultado, grafica=grafica)

if __name__ == "__main__":
    app.run(debug=True)