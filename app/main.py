from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

# Import ALL models (required for table creation)
from app.models import user, survey, question, response, answer, organization

# Import routes
from app.routes import auth
from app.routes import survey as survey_routes
from app.routes import question as question_routes
from app.routes import response as response_routes
from app.routes import analytics, public, org, team

# Initialize FastAPI app
app = FastAPI()


# Create database tables
def init_db():
    """
    Initialize database by creating all tables.

    This uses SQLAlchemy metadata to create tables
    defined in models if they do not already exist.
    """
    Base.metadata.create_all(bind=engine)


init_db()


# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (can restrict in production)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ================= ROUTES =================

# Authentication routes
app.include_router(auth.router, prefix="/auth", tags=["Auth"])

# Organization & Team management
app.include_router(org.router, prefix="/org", tags=["Organization"])
app.include_router(team.router, prefix="/team", tags=["Team"])

# Core features
app.include_router(survey_routes.router, prefix="/surveys", tags=["Surveys"])
app.include_router(question_routes.router, prefix="/questions", tags=["Questions"])
app.include_router(response_routes.router, prefix="/responses", tags=["Responses"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])

# Public access APIs (no authentication)
app.include_router(public.router, prefix="/public", tags=["Public"])


# ================= ROOT =================

@app.get("/")
def root():
    """
    Root endpoint to verify backend is running.

    Returns:
        dict: Simple message indicating server status.
    """
    return {"message": "Nexora Backend is running"}


# ================= GLOBAL ERROR HANDLER =================

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """
    Global exception handler for catching unhandled errors.

    Args:
        request (Request): Incoming request
        exc (Exception): Raised exception

    Returns:
        JSONResponse: Standardized error response
    """
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Something went wrong",
            "error": str(exc)
        }
    )