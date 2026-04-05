import sympy as sp
import matplotlib.pyplot as plt
import numpy as np
import io, base64

from matplotlib.pyplot import yscale

x = sp.Symbol('x')

def derivar(funcion):
    return sp.diff(funcion, x)

def integrar(funcion):
    return sp.integrate(funcion, x)

def graficar(funcion_str):
    funcion = sp.sympify(funcion_str)
    sp_func = sp.lambdify(x, funcion, "numpy")
    xs = np.linspace(-10, 10, 400)
    ys = sp_func(xs)
    ys = np.ones_like(xs) * ys if np.isscalar(ys) else np.array(ys, dtype=float)  # evita picos infinitos (ej: tan(x))
    ys[np.abs(ys) > 1e10] = np.nan

    plt.figure()
    plt.plot(xs, ys, label=f"f(x)={funcion_str}", color="blue")
    plt.legend()
    plt.grid(True)

    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    grafica = base64.b64encode(buf.read()).decode("utf-8")
    plt.close()
    return grafica