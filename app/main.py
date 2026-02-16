from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.database import engine
from .models import user, settings, debt
from .api import auth, settings as settings_api, debts, monitoring

# Create database tables
user.Base.metadata.create_all(bind=engine)
settings.Base.metadata.create_all(bind=engine)
debt.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Debt Management API",
    description="Qarzlarni hisoblash va monitoring qilish tizimi",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router, prefix="/api")
app.include_router(settings_api.router, prefix="/api")
app.include_router(debts.router, prefix="/api")
app.include_router(monitoring.router, prefix="/api")

@app.get("/")
def root():
    return {
        "message": "Debt Management API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}