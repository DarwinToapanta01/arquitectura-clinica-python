import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from flask import Flask, request, jsonify
from db.db import obtener_conexion

app = Flask(__name__)
@app.route('/filtros/registrar', methods=['POST'])
def registrar_paciente():
    contexto = request.get_json()
    cedula = contexto.get('cedula')
    nombre = contexto.get('nombre')
    apellido = contexto.get('apellido')
    edad = contexto.get("edad")
    telefono = contexto.get('telefono')
    email = contexto.get('email')
    try:
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute('SELECT id from pacientes WHERE cedula = %s', (cedula,))
        paciente = cursor.fetchone()
        if paciente:
            cursor.close()
            conn.close()
            return jsonify({'estado': 'error', 'mensaje': f'El paciente ya está registrado con cedula {cedula}'}), 400
        cursor.execute('INSERT INTO pacientes (cedula, nombre, apellido, edad, telefono, email) VALUES (%s, %s, %s, %s, %s, %s)', (cedula, nombre, apellido, edad, telefono, email))
        paciente_id = cursor.lastrowid
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({'estado': 'ok', 'mensaje': f'Paciente registrado con éxito', 'datos': {'paciente_id': paciente_id}}), 201

    except Exception as error:
        return jsonify({'estado': 'error', 'mensaje': 'Error al registrar el paciente', 'error': str(error)}), 500
    
@app.route('/pacientes', methods=['GET'])
def obtener_pacientes():
    try:
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM pacientes ORDER BY id DESC')
        pacientes = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(pacientes), 200
    except Exception as error:
        return jsonify({'mensaje': 'Error al obtener los pacientes', 'error': str(error)}), 500
if __name__ == '__main__':
    app.run(port=5003, debug=True)