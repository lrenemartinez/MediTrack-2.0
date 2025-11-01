import sqlite3
import os
import time

DB_NAME = "meditrack.db"

def inicializar_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pacientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            apellido TEXT,
            edad INTEGER,
            historial TEXT
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS monitoreos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            apellido TEXT,
            presion TEXT,
            fecha TEXT
        )
    """)
    conn.commit()
    conn.close()

def guardar_paciente(nombre, apellido, edad, historial):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO pacientes (nombre, apellido, edad, historial) VALUES (?, ?, ?, ?)",
                   (nombre, apellido, edad, historial))
    conn.commit()
    conn.close()

def guardar_monitoreo(nombre, apellido, sistolica, diastolica):
    presion = f"{sistolica}/{diastolica}"
    fecha = time.ctime()
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO monitoreos (nombre, apellido, presion, fecha) VALUES (?, ?, ?, ?)",
                   (nombre, apellido, presion, fecha))
    conn.commit()
    conn.close()

def obtener_estadisticas():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM pacientes")
    total_pacientes = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM monitoreos")
    total_monitoreos = cursor.fetchone()[0]
    conn.close()
    return {
        'total_pacientes': total_pacientes,
        'total_monitoreos': total_monitoreos
    }

def obtener_pacientes():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT nombre, apellido, edad, historial FROM pacientes")
    pacientes = cursor.fetchall()
    conn.close()
    return pacientes

def obtener_monitoreos():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT nombre, apellido, presion, fecha FROM monitoreos")
    monitoreos = cursor.fetchall()
    conn.close()
    return monitoreos


def limpiar_archivos():
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM pacientes")
        cursor.execute("DELETE FROM monitoreos")
        conn.commit()
        conn.close()
        return ["✅ Registros eliminados de las tablas"]
    except Exception as e:
        return [f"❌ Error al limpiar las tablas: {e}"]


def evaluar_presion(sistolica, diastolica):
    if sistolica < 90 or diastolica < 60:
        return ("Hipotensión", "risk-warning", "⚠️ Presión más baja de lo normal")
    elif sistolica <= 120 and diastolica <= 80:
        return ("Normal", "risk-normal", "✅ Presión dentro del rango normal")
    elif 121 <= sistolica <= 129 and diastolica <= 80:
        return ("Elevada", "risk-warning", "⚠️ Presión arterial elevada")
    elif 130 <= sistolica <= 139 or 80 <= diastolica <= 89:
        return ("Hipertensión Etapa 1", "risk-warning", "⚠️ Hipertensión en etapa 1")
    elif sistolica >= 140 or diastolica >= 90:
        return ("Hipertensión Etapa 2", "risk-danger", "🚨 Hipertensión en etapa 2")
    else:
        return ("Consulta Médica", "risk-warning", "📞 Consulta con tu médico")
