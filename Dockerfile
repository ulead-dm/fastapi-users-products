# 1. Imagen base: usamos Python 3.11 en su versión slim (más liviana)
FROM python:3.11-slim
# 2. Establecer el directorio de trabajo dentro del contenedor
WORKDIR /app
# 3. Copiar SOLO el archivo de dependencias primero
# (esto aprovecha el caché de Docker: si requirements.txt no cambia,
# Docker no reinstala las dependencias en cada build)
COPY requirements.txt .
# 4. Instalar las dependencias
RUN pip install --no-cache-dir -r requirements.txt
# 5. Copiar el resto del código de la aplicación
COPY . .
# 6. Exponer el puerto en el que correrá la API
EXPOSE 8000
# 7. Comando para ejecutar la API cuando el contenedor inicie
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]