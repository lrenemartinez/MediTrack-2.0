from app import app

if __name__ == '__main__':
    print("🔍 Verificando estructura...")
    import os
    if os.path.exists('static/style.css'):
        print("✅ Archivo CSS encontrado")
    else:
        print("❌ Archivo CSS NO encontrado")
    
    app.run(debug=True, port=5001)