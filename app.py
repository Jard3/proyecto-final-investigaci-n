from flask import Flask, render_template, request
from vogel import vogel_method

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/resolver', methods=['POST'])
def resolver():
    filas = int(request.form['filas'])
    columnas = int(request.form['columnas'])

    # Leer matriz de costos
    costos = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            valor = float(request.form.get(f'costo_{i}_{j}', 0))
            fila.append(valor)
        costos.append(fila)

    # Obtener oferta y demanda (como listas de floats)
    supply = [float(x) for x in request.form.getlist('oferta[]')]
    demand = [float(x) for x in request.form.getlist('demanda[]')]

    allocation, total_cost = vogel_method(costos, supply, demand)

    return render_template('result.html',
                           costos=costos,
                           allocation=allocation,
                           total_cost=total_cost)

if __name__ == '__main__':
    app.run(debug=True)
