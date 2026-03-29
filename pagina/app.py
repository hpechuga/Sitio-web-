import os
import json
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(__file__), 'quejas.txt')

def cargar_quejas():
    if not os.path.exists(DATA_FILE):
        return []
    quejas_guardadas = []
    with open(DATA_FILE, encoding='utf-8') as archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea:
                continue
            try:
                quejas_guardadas.append(json.loads(linea))
            except json.JSONDecodeError:
                continue
    return quejas_guardadas

def guardar_queja(queja):
    with open(DATA_FILE, 'a', encoding='utf-8') as archivo:
        archivo.write(json.dumps(queja, ensure_ascii=False) + '\n')

def guardar_quejas():
    with open(DATA_FILE, 'w', encoding='utf-8') as archivo:
        for queja in quejas:
            archivo.write(json.dumps(queja, ensure_ascii=False) + '\n')

quejas = cargar_quejas()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/redactar')
def redactar():
    return render_template('formulario.html')

@app.route('/ver-reportes')
def ver_reportes():
    return render_template('reportes.html', quejas=quejas)

@app.route('/enviar', methods=['POST'])
def enviar_queja():
    nombre = request.form.get('nombre')
    ubicacion = request.form.get('ubicacion')
    descripcion = request.form.get('descripcion')

    if nombre and ubicacion:
        nueva_queja = {
            'nombre': nombre,
            'ubicacion': ubicacion,
            'descripcion': descripcion
        }
        quejas.append(nueva_queja)
        guardar_queja(nueva_queja)

    return redirect(url_for('ver_reportes'))

@app.route('/eliminar/<int:indice>')
def eliminar_queja(indice):
    if 0 <= indice < len(quejas):
        quejas.pop(indice)
        guardar_quejas()
    return redirect(url_for('ver_reportes'))

if __name__ == '__main__':
    app.run(debug=True)