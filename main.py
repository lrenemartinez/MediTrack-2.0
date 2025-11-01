"""
Ejecutar MediTrack
"""
from app import app

if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Cambia 5001 por cualquier número