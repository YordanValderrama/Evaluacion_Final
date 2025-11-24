from tokenize import detect_encoding

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    pintura = 9000
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        tarro_pintura = int(request.form['tarro_pintura'])

        if 18 <= edad <= 30:
            descuento = (pintura * tarro_pintura) * 0.15
        elif edad > 30:
            descuento = (pintura * tarro_pintura) * 0.25
        else:
            descuento = 0

        total_pagar = (pintura * tarro_pintura) - descuento
        return render_template('ejercicio1.html',
                               nombre=nombre,
                               edad=edad,
                               tarro_pintura=tarro_pintura,
                               descuento=descuento,
                               total_pagar=total_pagar
                               )

    return render_template('ejercicio1.html')

@app.route('/ejercicio2', methods=['GET', 'POST'])
def resultado2():
    if request.method == 'POST':
        usuario1 = "juan"
        password1 = "admin"
        usuario2 = "pepe"
        password2 = "user"
        usuario = request.form['usuario']
        password = request.form['password']
        if usuario == usuario1 and password == password1:
            mensaje = "Bienvenido Administrador juan"
        elif usuario == usuario2 and password == password2:
            mensaje = "Bienvenido Usuario pepe"
        else:
            mensaje = "Usuario o Contraseña Incorrectas"


        return render_template('ejercicio2.html',
                               usuario=usuario,
                               mensaje=mensaje
                               )
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)
