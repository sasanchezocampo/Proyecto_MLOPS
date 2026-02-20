# src/test_connection.py
from azure.ai.ml import MLClient
from azure.identity import DefaultAzureCredential

# 1. El "Carnet de Identidad" (Usa tu sesión de az login automáticamente)
credencial = DefaultAzureCredential()

# 2. Los datos de tu laboratorio en la nube
SUBSCRIPTION_ID = "9fe241f3-7d95-4d5e-ba7c-157df6971f17" 
RESOURCE_GROUP = "rg-flores-mlops"                 
WORKSPACE_NAME = "mlw-flores-dev"      

try:
    print("🔄 Intentando conectar con Azure Machine Learning...")
    
    # 3. Creamos el cliente que viajará a la nube
    ml_client = MLClient(
        credential=credencial,
        subscription_id=SUBSCRIPTION_ID,
        resource_group_name=RESOURCE_GROUP,
        workspace_name=WORKSPACE_NAME
    )
    
    # 4. Le pedimos a Azure que nos devuelva la información del Workspace
    workspace = ml_client.workspaces.get(WORKSPACE_NAME)
    
    print(f"✅ ¡Conexión Exitosa!")
    print(f"🏢 Conectado al Workspace: {workspace.name}")
    print(f"📍 Ubicación: {workspace.location}")

except Exception as e:
    print(f"🔥 Error en la conexión: {e}")