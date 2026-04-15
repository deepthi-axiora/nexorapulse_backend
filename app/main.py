from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

# ✅ Import ALL models (VERY IMPORTANT for table creation)
from app.models import user, survey, question, response, answer, organization

# ✅ Import routes (use aliases to avoid name conflicts)
from app.routes import auth
from app.routes import survey as survey_routes
from app.routes import question as question_routes
from app.routes import response as response_routes
from app.routes import analytics, public, org, team

app = FastAPI()

# ✅ Create tables
Base.metadata.create_all(bind=engine)

# ✅ Enable CORS (required for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#  Auth
app.include_router(auth.router, prefix="/auth", tags=["Auth"])

#  Organization & Team
app.include_router(org.router, prefix="/org", tags=["Organization"])
app.include_router(team.router, prefix="/team", tags=["Team"])

#  Core Features
app.include_router(survey_routes.router, prefix="/surveys", tags=["Surveys"])
app.include_router(question_routes.router, prefix="/questions", tags=["Questions"])
app.include_router(response_routes.router, prefix="/responses", tags=["Responses"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])

#  Public APIs
app.include_router(public.router, prefix="/public", tags=["Public"])
#  Root API
@app.get("/")
def root():
    return {"message": "Nexora Backend is running"}

#  Global error handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Something went wrong",
            "error": str(exc)
        }
    )