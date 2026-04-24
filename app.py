from flask import Flask, render_template, request

from funciones.Barrera import Barrera
from funciones.Taquilla import Taquilla
from funciones.Gimnasio import Gimnasio
from funciones.Panaderia import Panaderia
from funciones.Notas import Notas

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    resultados = None
    simulacion_actual = None
    
    if request.method == 'POST':
        simulacion_actual = request.form.get('simulacion')
        
        if simulacion_actual == 'barrera':
            resultados = Barrera()
        elif simulacion_actual == 'taquilla':
            resultados = Taquilla()
        elif simulacion_actual == 'gimnasio':
            resultados = Gimnasio()
        elif simulacion_actual == 'panaderia':
            resultados = Panaderia()
        elif simulacion_actual == 'notas':
            resultados = Notas()
            
    return render_template('index.html', resultados=resultados, simulacion_actual=simulacion_actual)

if __name__ == '__main__':
    app.run(debug=True)