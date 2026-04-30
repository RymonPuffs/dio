from flask import Flask, render_template, request
from rnumero import adivinar_numero

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/par', methods=['GET', 'POST'])
def par():
    resultado = None
    numero = None
    color = None
    
    if request.method == 'POST':
        try:
            numero = int(request.form.get('numero', ''))
            if numero % 2 == 0:
                resultado = f"El numero {numero} es PAR"
                color = "par"
            else:
                resultado = f"El numero {numero} es IMPAR"
                color = "impar"
        except ValueError:
            resultado = "Por favor, ingresa un numero valido"
            color = "error"
    
    return render_template('par.html', resultado=resultado, numero=numero, color=color)

@app.route('/adivina', methods=['GET', 'POST'])
def adivina():
    resultado = None
    color = None
    acierto = None
    
    if request.method == 'POST':
        try:
            usuario_num = int(request.form.get('numero', ''))
            resultado, color, acierto = adivinar_numero(usuario_num)
        except ValueError:
            resultado = "Por favor, ingresa un numero valido"
            color = "error"
    
    return render_template('adivina.html', resultado=resultado, color=color, acierto=acierto)

if __name__ == '__main__':
    app.run()
