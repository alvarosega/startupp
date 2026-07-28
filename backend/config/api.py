from ninja import NinjaAPI

api = NinjaAPI(
    title="Plataforma Delivery API",
    version="1.0.0",
    description="API REST principal para la plataforma de delivery",
    urls_namespace="api-v1",
)

@api.get("/health", tags=["Sistema"])
def health_check(request):
    """Endpoint de verificación de estado del servicio."""
    return {
        "status": "ok",
        "service": "delivery-api"
    }