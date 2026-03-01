# submit_job.py
from azure.ai.ml import MLClient, command
from azure.identity import DefaultAzureCredential

# 1. Nos conectamos (Igual que en test_connection)
credencial = DefaultAzureCredential()
ml_client = MLClient(
    credential=credencial,
    subscription_id="9fe241f3-7d95-4d5e-ba7c-157df6971f17", # Tu ID
    resource_group_name="rg-flores-mlops",
    workspace_name="mlw-flores-dev"
)

print("📦 Empaquetando el código y enviando a Azure ML...")

# 2. Definimos el Trabajo (Command Job)
# Le decimos a Azure: "Toma la carpeta src, usa este entorno y corre train.py"
job = command(
    code="./src",  # La carpeta que se va a subir a la nube
    command="python train.py", # El comando a ejecutar allá
    environment="AzureML-sklearn-1.0-ubuntu20.04-py38-cpu@latest", # Una máquina pre-configurada por Microsoft
    display_name="primer-entrenamiento-flores",
    experiment_name="experimento-regresion-ventas"
)

# 3. ¡FUEGO! Disparamos el trabajo a la nube
trabajo_enviado = ml_client.jobs.create_or_update(job)

print(f"✅ ¡Trabajo enviado con éxito!")
print(f"🔗 Puedes ver el progreso en vivo aquí: {trabajo_enviado.studio_url}")