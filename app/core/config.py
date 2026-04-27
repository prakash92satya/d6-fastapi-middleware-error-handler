from fastapi.middleware.cors import CORSMiddleware

def add_cors(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # change in production
        allow_credentials=True, 
        allow_methods=["*"], #Allows all HTTP methods: [GET,PUT,DELETE,POST]
        allow_headers=["*"], #Allows all headers []
    )