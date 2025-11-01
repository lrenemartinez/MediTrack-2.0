"""
MediTrack - App Flask Simplificada
"""
from flask import Flask, request, render_template_string
import services
services.inicializar_db()

app = Flask(__name__)

# Configurar la carpeta static explícitamente
app.static_folder = 'static'

# HTML base con CSS - CORREGIDO
HTML_BASE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MediTrack</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <div class="container">
        {}
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    stats = services.obtener_estadisticas()
    
    content = f"""
    <div class="header">
        <h1>MediTrack</h1>
        <p>Sistema de Monitoreo de Hipertensión</p>
    </div>
    
    <div class="stats-grid">
        <div class="stat-card">
            <div class="stat-number">{stats['total_pacientes']}</div>
            <div>Pacientes</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">{stats['total_monitoreos']}</div>
            <div>Monitoreos</div>
        </div>
    </div>
    
    <div class="nav-grid">
        <a href="/registrar" class="nav-card">
            <i>📁</i>
            <h3>Registrar Paciente</h3>
            <p>Agregar nuevo paciente</p>
        </a>
        
        <a href="/monitorear" class="nav-card">
            <i>📊</i>
            <h3>Monitorear Presión</h3>
            <p>Registrar medición</p>
        </a>
        
        <a href="/ver_registros" class="nav-card">
            <i>📋</i>
            <h3>Ver Registros</h3>
            <p>Consultar historial</p>
        </a>
        <a href="/limpiar" class="nav-card" style="border-color: var(--danger);">
            <i>🧹</i>
            <h3 style="color: var(--danger);">Limpiar Datos</h3>
            <p>Eliminar todos los registros</p>
        </a>
    </div>
    """
    
    return render_template_string(HTML_BASE.format(content))

# ... (las otras rutas se mantienen igual)
@app.route('/registrar', methods=['GET', 'POST'])
def registrar_paciente():
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        edad = request.form['edad']
        historial = request.form['historial']
        
        services.guardar_paciente(nombre, apellido, edad, historial)
        
        content = f"""
        <div class="result-card">
            <h2>✅ Paciente Registrado</h2>
            <p><strong>Nombre:</strong> {nombre} {apellido}</p>
            <p><strong>Edad:</strong> {edad} años</p>
            <p><strong>Historial:</strong> {historial}</p>
            <a href="/" class="btn">Volver al Inicio</a>
        </div>
        """
        return render_template_string(HTML_BASE.format(content))
    
    content = """
    <div class="form-container">
        <h2 class="form-title">📁 Registrar Paciente</h2>
        <form method="post">
            <div class="form-group">
                <label>Nombre:</label>
                <input type="text" name="nombre" class="form-control" required>
            </div>
            <div class="form-group">
                <label>Apellido:</label>
                <input type="text" name="apellido" class="form-control" required>
            </div>
            <div class="form-group">
                <label>Edad:</label>
                <input type="number" name="edad" class="form-control" required>
            </div>
            <div class="form-group">
                <label>Historial Médico:</label>
                <textarea name="historial" class="form-control" rows="3" required></textarea>
            </div>
            <button type="submit" class="btn">Registrar</button>
        </form>
        <a href="/" style="display:block; margin-top:1rem;">← Volver</a>
    </div>
    """
    return render_template_string(HTML_BASE.format(content))

@app.route('/monitorear', methods=['GET', 'POST'])
def monitorear_paciente():
    if request.method == 'POST':
        try:
            nombre = request.form['nombre']
            apellido = request.form['apellido']
            sistolica = int(request.form['sistolica'])
            diastolica = int(request.form['diastolica'])
        except:
            content = """
            <div class="result-card">
                <h2>❌ Error</h2>
                <p>Ingresa números válidos para la presión</p>
                <a href="/monitorear" class="btn">Intentar de nuevo</a>
            </div>
            """
            return render_template_string(HTML_BASE.format(content))
        
        nivel_riesgo, riesgo_clase, descripcion = services.evaluar_presion(sistolica, diastolica)
        services.guardar_monitoreo(nombre, apellido, sistolica, diastolica)
        
        content = f"""
        <div class="result-card">
            <h2>📊 Resultado</h2>
            <p><strong>Paciente:</strong> {nombre} {apellido}</p>
            <div class="pressure-display">{sistolica}/{diastolica} mmHg</div>
            <div class="risk-level {riesgo_clase}">{nivel_riesgo}</div>
            <p>{descripcion}</p>
            <a href="/" class="btn">Inicio</a>
            <a href="/monitorear" class="btn" style="background:#A23B72;">Nueva Medición</a>
        </div>
        """
        return render_template_string(HTML_BASE.format(content))
    
    content = """
    <div class="form-container">
        <h2 class="form-title">📊 Monitorear Presión</h2>
        <form method="post">
            <div class="form-group">
                <label>Nombre:</label>
                <input type="text" name="nombre" class="form-control" required>
            </div>
            <div class="form-group">
                <label>Apellido:</label>
                <input type="text" name="apellido" class="form-control" required>
            </div>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:1rem;">
                <div class="form-group">
                    <label>Sistólica:</label>
                    <input type="number" name="sistolica" class="form-control" required>
                </div>
                <div class="form-group">
                    <label>Diastólica:</label>
                    <input type="number" name="diastolica" class="form-control" required>
                </div>
            </div>
            <button type="submit" class="btn">Monitorear</button>
        </form>
        <a href="/" style="display:block; margin-top:1rem;">← Volver</a>
    </div>
    """
    return render_template_string(HTML_BASE.format(content))

@app.route('/ver_registros')
def ver_registros():
    pacientes = services.obtener_pacientes()
    monitoreos = services.obtener_monitoreos()
    
    def crear_tabla(titulo, datos, columnas):
        if not datos:
            return f"<h3>{titulo}</h3><p>No hay registros</p>"
        
        html = f"<h3>{titulo} ({len(datos)})</h3><table class='data-table'><tr>"
        for col in columnas:
            html += f"<th>{col}</th>"
        html += "</tr>"
        
        for fila in datos:
            html += "<tr>"
            for celda in fila:
                html += f"<td>{celda}</td>"
            html += "</tr>"
        html += "</table>"
        return html
    
    content = """
    <div class="header">
        <h1>📋 Registros</h1>
    </div>
    """
    
    content += "<div class='table-container'>"
    content += crear_tabla("👥 Pacientes", pacientes, ["Nombre", "Apellido", "Edad", "Historial"])
    content += "</div>"
    
    content += "<div class='table-container'>"
    content += crear_tabla("🫀 Monitoreos", monitoreos, ["Nombre", "Apellido", "Presión", "Fecha"])
    content += "</div>"
    
    content += "<div style='text-align:center;'><a href='/' class='btn'>Volver</a></div>"
    
    return render_template_string(HTML_BASE.format(content))

@app.route('/limpiar', methods=['GET', 'POST'])
def limpiar_registros():
    if request.method == 'POST':
        resultados = ()
        services.limpiar_archivos()
        
        content = """
        <div class="result-card">
            <div class="result-title">🧹 Limpieza Completada</div>
        """
        
        for resultado in resultados:
            content += f"<p>{resultado}</p>"
        
        content += """
            <a href="/" class="btn">Volver al Inicio</a>
        </div>
        """
        
        return render_template_string(HTML_BASE.format(content))
    
    content = """
    <div class="form-container">
        <h2 class="form-title" style="color: var(--danger);">🧹 Limpiar Todos los Registros</h2>
        
        <div style="background: #FDEDEC; padding: 1.5rem; border-radius: 8px; margin-bottom: 2rem; border-left: 4px solid var(--danger);">
            <h4 style="color: var(--danger); margin-bottom: 1rem;">⚠️ Advertencia</h4>
            <p>Esta acción eliminará permanentemente:</p>
            <ul style="text-align: left; padding-left: 1.5rem; margin-top: 0.5rem;">
                <li>Todos los registros de pacientes</li>
                <li>Todo el historial de monitoreos</li>
                <li>Todos los datos del sistema</li>
            </ul>
            <p style="margin-top: 1rem; font-weight: bold;">Esta acción no se puede deshacer.</p>
        </div>
        
        <form method="post">
            <button type="submit" class="btn btn-danger">Confirmar Limpieza Total</button>
        </form>
        
        <a href="/" class="back-link">← Cancelar y volver al menú principal</a>
    </div>
    """
    
    return render_template_string(HTML_BASE.format(content))


if __name__ == '__main__':
    app.run(debug=True)