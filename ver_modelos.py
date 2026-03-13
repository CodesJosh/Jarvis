import os
from groq import Groq
from dotenv import load_dotenv

# Cargar la API Key
load_dotenv()

try:
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    print("📡 Consultando a Groq los modelos disponibles...\n")
    models = client.models.list()
    
    print(f"{'ID DEL MODELO':<30} | {'DESARROLLADOR':<15}")
    print("-" * 50)
    
    for model in models.data:
        # Filtramos para mostrar solo los útiles (Llama, Mixtral, Gemma)
        print(f"{model.id:<30} | {model.owned_by:<15}")

except Exception as e:
    print(f"Error: {e}")