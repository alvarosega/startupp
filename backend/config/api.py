from ninja import NinjaAPI
from app.authentication.api.v1 import router as auth_router

api = NinjaAPI(
    title="Marketplace Core API",
    version="1.0.0",
    docs_url="/docs"
)

# Montaje del router de Autenticación
api.add_router("/v1/auth", auth_router)