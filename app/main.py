# app/main.py
import sys
from contextlib import asynccontextmanager

import structlog
from fastapi import FastAPI
from pydantic import ValidationError

from app.api.errors import add_error_handlers
from app.api.limits import BodySizeLimit
from app.api.routes import appointments, chat, doctors, documents, health
from app.core.config import get_settings
from app.core.logging import setup_logging
from app.db.database import check_database, make_engine
from app.providers.llm.openai_compatible import OpenAICompatibleLLM
from app.repositories.appointments import InMemoryAppointmentRepository
from app.repositories.doctors import DoctorRepository
from app.repositories.documents import InMemoryDocumentRepository
from app.repositories.files import FileStore
from app.services.answer import AnswerService
from app.services.booking import BookingService
from app.services.ingestion import IngestionService

logger = structlog.get_logger()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Runs once when the server starts (before `yield`) and once when it stops (after)."""
    settings = app.state.settings

    # The database first: if it's not there, stop now with a clear message
    app.state.engine = make_engine(settings.DATABASE_URL)
    await check_database(app.state.engine)

    llm = OpenAICompatibleLLM(settings)
    app.state.answer_service = AnswerService(llm, settings)
    app.state.booking_service = BookingService(
        DoctorRepository(settings.DOCTORS_PATH),
        InMemoryAppointmentRepository(),
    )
    app.state.ingestion_service = IngestionService(
        FileStore(settings.UPLOAD_DIR, settings.max_upload_bytes),
        InMemoryDocumentRepository(),
        settings,
    )
    logger.info("app_ready", app=settings.APP_NAME)
    yield
    logger.info("app_shutting_down", app=settings.APP_NAME)
    await app.state.engine.dispose()


def create_app() -> FastAPI:
    # 1. Settings first: if anything is missing, stop here with a clear message
    try:
        settings = get_settings()
    except ValidationError as error:
        # Show only the setting's name and the problem, never the values (they may be secrets)
        problems = []
        for problem in error.errors():
            # A rule about two settings together (like CHUNK_OVERLAP) has no single field name
            name = problem["loc"][0] if problem["loc"] else "settings"
            problems.append(f"  {name}: {problem['msg']}")
        sys.exit("Configuration error. Check your .env file:\n" + "\n".join(problems))

    # 2. Logging, then the app itself
    setup_logging(settings.LOG_LEVEL, settings.LOG_FORMAT)
    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="Answers clinic questions, books appointments and takes in clinic documents at Nile Family Clinic.",
        lifespan=lifespan,
    )
    app.state.settings = settings

    # 3. No request bigger than the upload limit (plus a little room for the form around the file)
    app.add_middleware(BodySizeLimit, max_bytes=settings.max_upload_bytes + 64 * 1024)

    # 4. One error shape for everything, then one router per feature
    add_error_handlers(app)
    app.include_router(health.router)
    app.include_router(chat.router)
    app.include_router(doctors.router)
    app.include_router(appointments.router)
    app.include_router(documents.router)
    return app


app = create_app()
