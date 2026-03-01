# src/train.py
import pandas as pd
from sklearn.linear_model import LinearRegression
import mlflow

def main():
    print("🚀 Iniciando el entrenamiento en la nube de Azure ML...")
    
    # 1. Encendemos el rastreador automático (MLflow)
    mlflow.autolog()
    
    # 2. Datos simulados (Aquí luego conectaremos tu capa Silver)
    datos = {
        "quantity": [1, 2, 3, 4, 5, 10, 15],
        "total_amount": [10.5, 21.0, 31.5, 42.0, 52.5, 105.0, 157.5]
    }
    df = pd.DataFrame(datos)
    
    X = df[['quantity']]
    y = df['total_amount']
    
    # 3. Entrenamos el algoritmo
    print("🧠 Aprendiendo los patrones de venta...")
    modelo = LinearRegression()
    modelo.fit(X, y)
    
    # 4. Probamos una predicción rápida
    prediccion = modelo.predict([[8]])
    print(f"✅ ¡Listo! Si alguien compra 8 flores, el total será aprox: ${prediccion[0]:.2f}")

if __name__ == "__main__":
    main()