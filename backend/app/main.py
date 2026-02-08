"""
FastAPI application for AI Empathy Diary backend.

This application provides REST API endpoints for:
- Analyzing diary entries (emotion detection + empathy response)
- Storing and retrieving diary entries
- Managing diary entries (delete)

Features:
- OpenRouter API integration for AI analysis
- SQLite database for entry persistence
- CORS enabled for local development
- Comprehensive error handling and logging
"""
import logging
from contextlib import asynccontextmanager
from typing import List

from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.database import get_db, init_db
from app.models import DiaryEntry
from app.schemas import (
    AnalyzeRequest,
    AnalyzeResponse,
    CreateEntryRequest,
    DiaryEntryResponse,
    DiaryEntriesResponse,
    ErrorResponse,
)
from app.services.ai_service import ai_service

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager.
    Initializes database on startup.
    """
    logger.info("Starting up AI Empathy Diary backend...")

    # Initialize database tables
    init_db()
    logger.info("Database initialized successfully")

    yield

    logger.info("Shutting down AI Empathy Diary backend...")


# Create FastAPI application
app = FastAPI(
    title="AI Empathy Diary API",
    description="Backend API for AI-powered emotional diary with empathy responses",
    version="1.0.0",
    lifespan=lifespan,
)

# Configure CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:8080",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:8080",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Health"])
async def root():
    """Root endpoint - API health check."""
    return {
        "status": "healthy",
        "service": "AI Empathy Diary API",
        "version": "1.0.0",
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "database": "connected",
        "ai_service": "ready",
    }


@app.post(
    "/api/analyze",
    response_model=AnalyzeResponse,
    status_code=status.HTTP_200_OK,
    responses={
        400: {"model": ErrorResponse, "description": "Invalid input"},
        500: {"model": ErrorResponse, "description": "AI service error"},
        503: {"model": ErrorResponse, "description": "Service unavailable"},
    },
    tags=["Analysis"],
    summary="Analyze diary entry",
    description="Analyze diary entry text to detect emotion and generate empathetic AI response",
)
async def analyze_entry(request: AnalyzeRequest):
    """
    Analyze diary entry and return emotion + empathetic response.

    This endpoint:
    1. Validates the input text (3-300 characters)
    2. Calls OpenRouter API to detect emotion
    3. Generates empathetic response based on detected emotion
    4. Returns both emotion and response

    Args:
        request: AnalyzeRequest containing user's diary text

    Returns:
        AnalyzeResponse with detected emotion and AI response

    Raises:
        HTTPException: If analysis fails or API is unavailable
    """
    try:
        logger.info(f"Analyzing entry: {request.text[:50]}...")

        # Call AI service to analyze entry
        emotion, ai_response = await ai_service.analyze_entry(request.text)

        logger.info(f"Analysis successful - Emotion: {emotion}")

        return AnalyzeResponse(
            emotion=emotion,
            ai_response=ai_response,
        )

    except Exception as e:
        logger.error(f"Analysis failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"일기 분석 중 오류가 발생했습니다: {str(e)}",
        )


@app.post(
    "/api/entries",
    response_model=DiaryEntryResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {"model": ErrorResponse, "description": "Invalid input"},
        500: {"model": ErrorResponse, "description": "Database error"},
    },
    tags=["Entries"],
    summary="Create diary entry",
    description="Save a new diary entry with text, emotion, and AI response",
)
def create_entry(
    request: CreateEntryRequest,
    db: Session = Depends(get_db),
):
    """
    Create and save a new diary entry.

    Args:
        request: CreateEntryRequest with entry data
        db: Database session

    Returns:
        DiaryEntryResponse with saved entry details

    Raises:
        HTTPException: If entry creation fails
    """
    try:
        logger.info("Creating new diary entry...")

        # Create new diary entry
        entry = DiaryEntry(
            text=request.text,
            emotion=request.emotion,
            ai_response=request.ai_response,
        )

        # Save to database
        db.add(entry)
        db.commit()
        db.refresh(entry)

        logger.info(f"Entry created successfully with ID: {entry.id}")

        return DiaryEntryResponse.model_validate(entry)

    except Exception as e:
        logger.error(f"Entry creation failed: {str(e)}")
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"일기 저장 중 오류가 발생했습니다: {str(e)}",
        )


@app.get(
    "/api/entries",
    response_model=DiaryEntriesResponse,
    status_code=status.HTTP_200_OK,
    responses={
        500: {"model": ErrorResponse, "description": "Database error"},
    },
    tags=["Entries"],
    summary="Get all diary entries",
    description="Retrieve all diary entries in reverse chronological order (newest first)",
)
def get_entries(
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    """
    Get all diary entries.

    Args:
        limit: Maximum number of entries to return (default: 100)
        offset: Number of entries to skip (default: 0)
        db: Database session

    Returns:
        DiaryEntriesResponse with list of entries and total count

    Raises:
        HTTPException: If retrieval fails
    """
    try:
        logger.info(f"Retrieving entries (limit: {limit}, offset: {offset})...")

        # Get total count
        total = db.query(DiaryEntry).count()

        # Get entries in reverse chronological order
        entries = (
            db.query(DiaryEntry)
            .order_by(DiaryEntry.created_at.desc())
            .offset(offset)
            .limit(limit)
            .all()
        )

        logger.info(f"Retrieved {len(entries)} entries out of {total} total")

        return DiaryEntriesResponse(
            entries=[DiaryEntryResponse.model_validate(entry) for entry in entries],
            total=total,
        )

    except Exception as e:
        logger.error(f"Entry retrieval failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"일기 목록 조회 중 오류가 발생했습니다: {str(e)}",
        )


@app.delete(
    "/api/entries/{entry_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={
        404: {"model": ErrorResponse, "description": "Entry not found"},
        500: {"model": ErrorResponse, "description": "Database error"},
    },
    tags=["Entries"],
    summary="Delete diary entry",
    description="Delete a specific diary entry by ID",
)
def delete_entry(
    entry_id: int,
    db: Session = Depends(get_db),
):
    """
    Delete a diary entry by ID.

    Args:
        entry_id: ID of the entry to delete
        db: Database session

    Returns:
        204 No Content on success

    Raises:
        HTTPException: If entry not found or deletion fails
    """
    try:
        logger.info(f"Deleting entry with ID: {entry_id}...")

        # Find entry
        entry = db.query(DiaryEntry).filter(DiaryEntry.id == entry_id).first()

        if not entry:
            logger.warning(f"Entry not found: {entry_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"일기를 찾을 수 없습니다: {entry_id}",
            )

        # Delete entry
        db.delete(entry)
        db.commit()

        logger.info(f"Entry deleted successfully: {entry_id}")

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Entry deletion failed: {str(e)}")
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"일기 삭제 중 오류가 발생했습니다: {str(e)}",
        )


@app.get(
    "/api/entries/{entry_id}",
    response_model=DiaryEntryResponse,
    status_code=status.HTTP_200_OK,
    responses={
        404: {"model": ErrorResponse, "description": "Entry not found"},
        500: {"model": ErrorResponse, "description": "Database error"},
    },
    tags=["Entries"],
    summary="Get single diary entry",
    description="Retrieve a specific diary entry by ID",
)
def get_entry(
    entry_id: int,
    db: Session = Depends(get_db),
):
    """
    Get a single diary entry by ID.

    Args:
        entry_id: ID of the entry to retrieve
        db: Database session

    Returns:
        DiaryEntryResponse with entry details

    Raises:
        HTTPException: If entry not found or retrieval fails
    """
    try:
        logger.info(f"Retrieving entry with ID: {entry_id}...")

        # Find entry
        entry = db.query(DiaryEntry).filter(DiaryEntry.id == entry_id).first()

        if not entry:
            logger.warning(f"Entry not found: {entry_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"일기를 찾을 수 없습니다: {entry_id}",
            )

        logger.info(f"Entry retrieved successfully: {entry_id}")

        return DiaryEntryResponse.model_validate(entry)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Entry retrieval failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"일기 조회 중 오류가 발생했습니다: {str(e)}",
        )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info",
    )
