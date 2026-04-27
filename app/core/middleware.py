import time
from starlette.middleware.base import BaseHTTPMiddleware

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start_time = time.time() #gives current timestamp in seconds
        print(f"➡️ Request: {request.method} {request.url}")   #incoming HTTP request

        response = await call_next(request)

        process_time = time.time() - start_time
        print(f"⬅️ Response status: {response.status_code} | Time: {process_time:.4f}s")

        return response  #Sends response back to client