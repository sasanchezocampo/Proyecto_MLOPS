# src/train.py
import argparse
import pandas as pd
from sklearn.linear_model import LinearRegression
import mlflow
import os

def main(args):
    # 1. Encender el rastreador de Azure ML
    mlflow.autolog()
    
    print(f"Leyendo datos desde: {args.data_path}")
    # En producción, Azure ML inyectará la ruta de tu capa SILVER aquí
    df = pd.read_parquet(args.data_path)
    
    X = df[['quantity']]
    y = df['total_amount']
    
    with mlflow.start_run():
        print("Entrenando modelo de Regresión...")
        modelo = LinearRegression()
        modelo.fit(X, y)
        print("¡Entrenamiento exitoso!")

if __name__ == "__main__":
    # 🔵 DATO IMPORTANTE: Usamos 'argparse' para que Azure DevOps 
    # pueda inyectar variables (como la ruta de los datos) desde afuera.
    parser = argparse.ArgumentParser()
    parser.add_argument("--data_path", type=str, help="Ruta a los datos Silver")
    args = parser.parse_args()
    main(args)