.PHONY: init-auth

# Rutas dentro de backend/app/
APP_DIR := backend/app/authentication
SHARED_DIR := backend/app/shared

init-auth:
	@echo "Creando estructura del módulo dentro de backend/app/..."
	# Creación de directorios necesarios
	mkdir -p $(APP_DIR)/api
	mkdir -p $(SHARED_DIR)/utils
	mkdir -p $(SHARED_DIR)/events
	
	# Creación de archivos Python base (sin duplicar como carpetas)
	touch backend/app/__init__.py
	touch $(APP_DIR)/__init__.py
	touch $(APP_DIR)/apps.py
	touch $(APP_DIR)/models.py
	touch $(APP_DIR)/schemas.py
	touch $(APP_DIR)/selectors.py
	touch $(APP_DIR)/services.py
	touch $(APP_DIR)/api/__init__.py
	touch $(APP_DIR)/api/v1.py
	touch $(SHARED_DIR)/__init__.py
	touch $(SHARED_DIR)/exceptions.py
	touch $(SHARED_DIR)/events/__init__.py
	touch $(SHARED_DIR)/utils/uuid.py
	@echo "Estructura generada correctamente sin duplicados."