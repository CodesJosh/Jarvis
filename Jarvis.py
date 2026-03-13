import os
import asyncio
import subprocess
import speech_recognition as sr
import whisper
import edge_tts
import pygame
from groq import Groq
from dotenv import load_dotenv
import warnings

# --- CONFIGURACIÓN DE USUARIO ---
# Voces masculinas recomendadas: 
# "es-MX-JorgeNeural" (Mexicano, serio)
# "es-AR-TomasNeural" (Argentino, joven)
# "es-ES-AlvaroNeural" (Español, tipo mayordomo clásico)
VOZ_ELEGIDA = "es-ES-AlvaroNeural" 

# Volumen del asistente (0.1 es bajo, 1.0 es máximo)
VOLUMEN = 0.4 

# --- CONFIGURACIÓN TÉCNICA ---
warnings.filterwarnings("ignore") # Ocultar advertencias de Whisper
load_dotenv()

# Verificar API Key
KEY_GROQ = os.getenv("GROQ_API_KEY")
if not KEY_GROQ:
    print("❌ ERROR: No encontré la API Key de Groq en el archivo .env")
    exit()

client_groq = Groq(api_key=KEY_GROQ)

# Prompt del sistema
NOMBRE_ASISTENTE = "Jarvis"
SYSTEM_PROMPT = f"""Eres {NOMBRE_ASISTENTE}, un asistente virtual inteligente y sarcástico. 
Responde de manera breve y precisa. Tu dueño es un experto en IT.
Si te piden abrir un programa, responde solo 'Abriendo [nombre]'.
No uses markdown, solo texto plano."""

# Cargar modelo Whisper (CPU)
print(f"⚙️  Cargando sistema auditivo (Whisper Base)...")
try:
    model = whisper.load_model("base")
    print("✅ Sistema en línea.")
except Exception as e:
    print(f"❌ Error cargando Whisper. ¿Instalaste FFmpeg? {e}")
    exit()

# --- FUNCIONES ---

def escuchar_whisper():
    """Graba audio con límite de tiempo para evitar bloqueos."""
    r = sr.Recognizer()
    
    # Ajuste para evitar que se quede escuchando ruido eléctrico
    r.energy_threshold = 500 # Umbral de sensibilidad (Sube a 500 si hay mucho ruido)
    r.dynamic_energy_threshold = True
    
    with sr.Microphone() as source:
        print("\n🎤 Escuchando... (Tienes 5 segundos)")
        r.adjust_for_ambient_noise(source, duration=0.5)
        
        try:
            # phrase_time_limit=5: CORTA la grabación a los 5 seg pase lo que pase
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            
            print("⏳ Procesando audio...")
            
            # Guardar temporalmente
            with open("temp_comand.wav", "wb") as f:
                f.write(audio.get_wav_data())
            
            # Transcribir
            result = model.transcribe("temp_comand.wav", language="es", fp16=False)
            texto = result["text"].strip()
            
            if texto:
                print(f"👂 Tú: {texto}")
                return texto
            return None
            
        except sr.WaitTimeoutError:
            print("... (Silencio)") # No hablaste a tiempo
            return None
        except Exception as e:
            print(f"Error técnico al escuchar: {e}")
            return None

def ejecutar_accion(texto):
    """Control de PC"""
    texto = texto.lower()
    
    if "navegador" in texto or "chrome" in texto:
        subprocess.Popen("start chrome", shell=True)
        return "Abriendo el navegador."
    
    elif "bloc de notas" in texto:
        subprocess.Popen("notepad.exe")
        return "Abriendo notas."
        
    elif "calculadora" in texto:
        subprocess.Popen("calc.exe")
        return "Calculadora lista."
    
    return None

def pensar_llm(texto_usuario):
    """Cerebro Groq"""
    try:
        completion = client_groq.chat.completions.create(
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": texto_usuario}
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.7,
            max_tokens=100,
        )
        return completion.choices[0].message.content
    except Exception as e:
        print(f"\n❌ ERROR REAL DE GROQ: {e}\n") # <--- ESTA LÍNEA ES CLAVE
        return "Tuve un error de conexión."

async def hablar_tts(texto):
    """Voz Masculina con control de volumen"""
    print(f"🤖 {NOMBRE_ASISTENTE}: {texto}")
    OUTPUT_FILE = "respuesta.mp3"
    
    # Generar audio
    communicate = edge_tts.Communicate(texto, VOZ_ELEGIDA)
    await communicate.save(OUTPUT_FILE)
    
    # Reproducir con volumen ajustado
    pygame.mixer.init()
    pygame.mixer.music.load(OUTPUT_FILE)
    pygame.mixer.music.set_volume(VOLUMEN) # AQUÍ SE BAJA EL VOLUMEN
    pygame.mixer.music.play()
    
    while pygame.mixer.music.get_busy():
        await asyncio.sleep(0.1)
        
    pygame.mixer.quit()
    
    # Limpieza
    try:
        os.remove(OUTPUT_FILE)
    except:
        pass

# --- MAIN ---

async def main():
    await hablar_tts("Sistemas iniciados. Estoy listo señor.")
    
    while True:
        texto_usuario = escuchar_whisper()
        
        if texto_usuario:
            # Comandos de salida
            if any(p in texto_usuario.lower() for p in ["apagar", "silencio", "chao", "adiós"]):
                await hablar_tts("Cerrando sesión. Hasta luego.")
                break
            
            # 1. Intentar ejecutar acción física
            respuesta_accion = ejecutar_accion(texto_usuario)
            if respuesta_accion:
                await hablar_tts(respuesta_accion)
                continue 
            
            # 2. Si no es acción, pensar respuesta
            respuesta_ia = pensar_llm(texto_usuario)
            await hablar_tts(respuesta_ia)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nPrograma detenido.")