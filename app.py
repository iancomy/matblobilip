from flask import Flask, render_template, request
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

app = Flask(__name__)

def to_float_safe(v):
    try:
        if v is None or v == "":
            return None
        return float(v)
    except:
        return None

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    erro = None

    if request.method == "POST":
        op = request.form.get("operacao")

        num1 = to_float_safe(request.form.get("num1"))
        num2 = to_float_safe(request.form.get("num2"))
        num3 = to_float_safe(request.form.get("num3"))

        if op == "quadratica":
            return calc_quadratica(num1, num2, num3)

        ops_2 = {"+","-","*","/","pow","area_ret","media","percent"}
        ops_1 = {"sqrt","neg","fact","log","area_circ","circunf","area_quad","area_tri","dobro","triplo"}

        if op in ops_2 and (num1 is None or num2 is None):
            erro = "Preencha os dois números!!"
        elif op in ops_1 and num1 is None:
            erro = "Preencha o número 1!!"
        else:
            try:
                if op == "+":
                    resultado = num1 + num2
                elif op == "-":
                    resultado = num1 - num2
                elif op == "*":
                    resultado = num1 * num2
                elif op == "/":
                    resultado = "erro: divisão por zero" if num2 == 0 else num1 / num2
                elif op == "sqrt":
                    resultado = math.sqrt(num1)
                elif op == "pow":
                    resultado = num1 ** num2
                elif op == "percent":
                    resultado = num1 * (num2 / 100)
                elif op == "neg":
                    resultado = -num1
                elif op == "fact":
                    resultado = math.factorial(int(num1))
                elif op == "log":
                    resultado = math.log(num1)
                elif op == "area_circ":
                    resultado = math.pi * (num1 ** 2)
                elif op == "circunf":
                    resultado = 2 * math.pi * num1
                elif op == "area_quad":
                    resultado = num1 * num1
                elif op == "area_ret":
                    resultado = num1 * num2
                elif op == "area_tri":
                    resultado = (num1 * num2) / 2
                elif op == "dobro":
                    resultado = num1 * 2
                elif op == "triplo":
                    resultado = num1 * 3
                elif op == "media":
                    resultado = (num1 + num2) / 2

            except Exception as e:
                erro = f"Erro ao calcular: {e}"

    return render_template("index.html", resultado=resultado, erro=erro)


@app.route("/quadratica")
def calc_quadratica(a=None, b=None, c=None):
    if a is None:
        a = to_float_safe(request.args.get("a"))
        b = to_float_safe(request.args.get("b"))
        c = to_float_safe(request.args.get("c"))

    erro = None
    info = None
    roots = None

    if a is None or b is None or c is None:
        erro = "Preencha A, B e C"
        return render_template("quadratica.html", erro=erro)

    if a == 0:
        erro = "Isso não é equação do 2º grau (A ≠ 0)."
        return render_template("quadratica.html", erro=erro)

    delta = b*b - 4*a*c

    if delta < 0:
        info = f"Delta = {delta}. Não possui raízes reais."
        roots = None
    else:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        roots = (x1, x2)
        info = f"Delta = {delta}. Raízes reais encontradas."

    # --- gerar gráfico ---
    x = np.linspace(-10, 10, 400)
    y = a*x*x + b*x + c

    plt.figure(figsize=(6,4))
    plt.axhline(0)
    plt.axvline(0)
    plt.plot(x, y)
    plt.title(f"Parábola: {a}x² + {b}x + {c}")
    plt.savefig("static/graph.png")
    plt.close()

    return render_template(
        "quadratica.html",
        a=a, b=b, c=c,
        info=info,
        roots=roots,
        delta=delta,
        erro=erro
    )


if __name__ == "__main__":
    app.run(debug=True)