from fastapi import FastAPI
from app.api.routes import router
from app.core.middleware import LoggingMiddleware
from app.core.exception_handler import global_exception_handler
from app.core.config import add_cors

app = FastAPI()

# Middleware
app.add_middleware(LoggingMiddleware)

# CORS
add_cors(app)

# Routes
app.include_router(router)

# Global Exception Handler
app.add_exception_handler(Exception, global_exception_handler)