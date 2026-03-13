# 🤖 Jarvis: The Sarcastic AI Assistant

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Groq-Llama_3.3-f34f29?style=for-the-badge" alt="Groq">
  <img src="https://img.shields.io/badge/Whisper-OpenAI-000000?style=for-the-badge&logo=openai" alt="Whisper">
  <img src="https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge" alt="Status">
</p>

---

# 🇪🇸 Descripción

**Jarvis** es un asistente virtual de escritorio diseñado para desarrolladores y entusiastas de la tecnología.
A diferencia de otros asistentes, Jarvis utiliza el modelo **Llama 3.3 (70B)** para ofrecer respuestas con una personalidad **sarcástica, directa y eficiente**.

El sistema combina **reconocimiento de voz local**, **inferencia en la nube de alta velocidad** y **síntesis de voz neural** para crear una experiencia de asistente natural.

---

## 🛠️ Tech Stack

* 🎤 **Reconocimiento de voz:** OpenAI Whisper (ejecución local)
* 🧠 **Modelo de lenguaje:** Llama-3.3-70b-Versatile (vía Groq API)
* 🔊 **Text-to-Speech:** Microsoft Edge-TTS
* ⚙️ **Core:** Python (Asyncio + Pygame para manejo de audio)

---

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/CodesJosh/Jarvis.git
cd Jarvis
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar variables de entorno

Crea un archivo `.env` y agrega tu clave de Groq:

```env
GROQ_API_KEY=tu_api_key_aqui
```

---

## 🎮 Uso y Ajustes

Para iniciar el asistente:

```bash
python Jarvis.py
```

### Personalización

Puedes modificar el comportamiento del asistente editando algunas variables dentro de `Jarvis.py`:

* **VOZ_ELEGIDA** → cambiar idioma o género de la voz
* **SYSTEM_PROMPT** → ajustar la personalidad o nivel de sarcasmo

Para ver los modelos disponibles en Groq:

```bash
python ver_modelos.py
```

---

# 🇺🇸 Description

**Jarvis** is a desktop virtual assistant built for developers and tech enthusiasts.
Unlike traditional assistants, it uses the **Llama 3.3 (70B)** model to provide **concise, sarcastic, and highly efficient responses**.

The system integrates **local speech recognition**, **high-speed cloud inference**, and **neural text-to-speech** to create a natural AI assistant experience.

---

## 🛠️ Tech Stack

* 🎤 **Speech-to-Text:** OpenAI Whisper (Local execution)
* 🧠 **LLM Engine:** Llama-3.3-70b-Versatile via Groq Cloud
* 🔊 **Text-to-Speech:** Microsoft Edge-TTS
* ⚙️ **Core:** Python (Asyncio & Pygame)

---

## 🚀 Setup

### 1. Clone the repository

```bash
git clone https://github.com/CodesJosh/Jarvis.git
cd Jarvis
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

---

## 🎮 Usage & Customization

Run the assistant:

```bash
python Jarvis.py
```

### Customization

You can tweak the assistant's behavior inside **Jarvis.py**:

* **VOZ_ELEGIDA** → change language or voice gender
* **SYSTEM_PROMPT** → adjust personality or sarcasm level

To list available Groq models:

```bash
python ver_modelos.py
```

---

## 📂 Project Structure

```
.
├── Jarvis.py           # Main logic and event loop
├── ver_modelos.py      # Utility to list available Groq models
├── requirements.txt    # Python dependencies
└── .env.example        # Environment variable template
```

---

## 👤 Author

Developed by **CodesJosh**
