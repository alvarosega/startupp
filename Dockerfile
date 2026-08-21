FROM python:3.14-slim

# Instalar dependencias del sistema (incluyendo GDAL)
RUN apt-get update && apt-get install -y \
    gdal-bin \
    libgdal-dev \
    binutils \
    libproj-dev \
    && rm -rf /var/lib/apt/lists/*

# Variables de entorno para GDAL
ENV GDAL_LIBRARY_PATH=/usr/lib/x86_64-linux-gnu/libgdal.so
ENV CPLUS_INCLUDE_PATH=/usr/include/gdal
ENV C_INCLUDE_PATH=/usr/include/gdal

# Establecer directorio de trabajo
WORKDIR /app

# Copiar archivos de dependencias
COPY pyproject.toml ./

# Instalar dependencias Python
RUN pip install --no-cache-dir -e .

# Copiar el resto del código fuente
COPY . .

# Exponer el puerto de Django
EXPOSE 8000

# Comando para ejecutar el servidor (modo desarrollo)
CMD ["python", "backend/manage.py", "runserver", "0.0.0.0:8000"]