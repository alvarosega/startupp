from ninja import NinjaAPI
from app.authentication.api.v1 import router as auth_router

api = NinjaAPI()

api.add_router("/auth/", auth_router)