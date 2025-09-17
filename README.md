# Proyecto de Traducción Namuy-Wam - Español

Este proyecto tiene como objetivo traducir frases y palabras entre el idioma **Namuy-Wam** y **Español** utilizando un modelo Transformer personalizado.  
La aplicación está compuesta por un **servidor local** desarrollado en FastAPI y un **bot de Telegram** que facilita la interacción con los usuarios.

---

## 🚀 Requisitos previos

Antes de ejecutar el proyecto, asegúrate de tener instalado lo siguiente:

- [Python 3.9+](https://www.python.org/downloads/)
- [pip](https://pip.pypa.io/en/stable/)
- Tener **Telegram** instalado en tu dispositivo
- Token de Telegram Bot (creado a través de [BotFather](https://core.telegram.org/bots#botfather))

### 📦 Dependencias de Python

Instala las dependencias necesarias ejecutando:

```bash
pip install -r requirements.txt
```

> **Nota:** Asegúrate de crear un entorno virtual para mantener aisladas las dependencias.

---

## ⚙️ Configuración del proyecto

1. Crea un archivo `.env` en la raíz del proyecto con el siguiente contenido:

    ```env
    TELEGRAM_TOKEN=tu_token_de_telegram_aqui
    OPENAI_API_KEY=tu_api_key_openai
    HF_TOKEN=tu_token_huggingface
    ```

2. Verifica que los archivos `server_local.py` y `bot.py` estén en la carpeta raíz.

---

## 🧑‍💻 Ejecución del proyecto

Sigue estos pasos para poner en marcha el sistema:

1. **Inicia el servidor local**

   Abre una terminal en la carpeta raíz del proyecto y ejecuta:

   ```bash
   python server_local.py
   ```

   Este servidor se encargará de procesar las peticiones y realizar las traducciones utilizando el modelo entrenado.

2. **Ejecuta el bot de Telegram**

   Sin cerrar la terminal anterior, abre **otra terminal** y ejecuta:

   ```bash
   python bot.py
   ```

   El bot quedará en espera para recibir mensajes de los usuarios.

3. **Interactúa con el bot**

   - Abre Telegram y busca el bot que configuraste con BotFather.
   - Envía una palabra o frase en **Español** o **Namuy-Wam**.
   - El bot responderá con la **traducción más cercana** o equivalente según el modelo.

---

## 📂 Estructura del proyecto

```
├── bot.py                 # Código del bot de Telegram
├── server_local.py        # Servidor FastAPI que maneja las traducciones
├── requirements.txt       # Dependencias del proyecto
├── .env                   # Variables de entorno (token del bot y API keys)
└── README.md              # Documentación del proyecto
```

---

## 📝 Ejemplo de uso

En Telegram:

- Entrada: `tun`  
- Respuesta: `cordillera`

---

## 🔹 Notas importantes

- El servidor local debe **estar ejecutándose** antes de iniciar el bot.
- Si necesitas exponer el servidor a internet para pruebas externas, puedes usar [NGROK](https://ngrok.com/).
- Asegúrate de que tu modelo de traducción esté entrenado y cargado correctamente en `server_local.py`.

---

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Si deseas mejorar este proyecto, crea un **fork**, realiza tus cambios y envía un **pull request**.

---

## 📜 Licencia

Este proyecto está bajo la licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más detalles.
