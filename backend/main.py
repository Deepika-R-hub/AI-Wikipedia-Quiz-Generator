"""
FastAPI main application
"""
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import json
from typing import List

import traceback
from database import get_db, init_db
from models import QuizEntry, QuizRequest, QuizResponse, QuizHistoryItem, QuizOutput    
from scraper import WikipediaScraper
from llm_quiz_generator import GroqQuizGenerator

app = FastAPI(title="AI Wiki Quiz Generator")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    print("[startup] calling init_db()")
    try:
        init_db()
        print("[startup] init_db() completed")
    except Exception as e:
        print("[startup] init_db() raised:", str(e))
        traceback.print_exc()
        raise

# Initialize components
print("[startup] initializing components: WikipediaScraper, QuizGenerator")
scraper = None
quiz_generator = None
try:
    scraper = WikipediaScraper()
    print("[startup] WikipediaScraper initialized")
except Exception as e:
    print("[startup] WikipediaScraper init failed:", str(e))
    traceback.print_exc()
    raise

try:
    quiz_generator = GroqQuizGenerator()
    print("[startup] QuizGenerator initialized")
except Exception as e:
    print("[startup] QuizGenerator init failed:", str(e))
    traceback.print_exc()
    raise

@app.get("/")
def read_root():
    return {
        "message": "AI Wiki Quiz Generator API",67        "version": "1.0.0",
        "endpoints": ["/generate_quiz", "/history", "/quiz/{id}"]
    }

@app.post("/generate_quiz", response_model=QuizResponse)
def generate_quiz(request: QuizRequest, db: Session = Depends(get_db)):
    """
    Generate quiz from Wikipedia URL
    
    Process:
    1. Scrape Wikipedia article
    2. Extract content
    3. Generate quiz using Gemini
    4. Save to database
    5. Return quiz data
    """
    try:
        # Validate URL
        if "wikipedia.org" not in request.url:
            raise HTTPException(status_code=400, detail="URL must be from Wikipedia")
        
        # Scrape Wikipedia
        title, content = scraper.scrape(request.url)
        
        if not content:
            raise HTTPException(status_code=400, detail="Could not extract article content")
        
        # Generate quiz using LLM
        quiz_output = quiz_generator.generate_quiz(title, content)
        
        # Serialize to JSON string
        quiz_json = json.dumps(quiz_output.model_dump())
        
        # Save to database
        db_entry = QuizEntry(
            url=request.url,
            title=quiz_output.title,
            quiz_data=quiz_json
        )
        db.add(db_entry)
        db.commit()
        db.refresh(db_entry)
        
        # Return response
        return QuizResponse(
            id=db_entry.id,
            url=db_entry.url,
            title=quiz_output.title,
            summary=quiz_output.summary,
            key_entities=quiz_output.key_entities,
            questions=quiz_output.questions,
            date_generated=db_entry.date_generated
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/history", response_model=List[QuizHistoryItem])
def get_history(db: Session = Depends(get_db)):
    """
    Get all quiz entries (history)
    """
    try:
        entries = db.query(QuizEntry).order_by(QuizEntry.date_generated.desc()).all()
        return entries
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch history: {str(e)}")

@app.get("/quiz/{quiz_id}", response_model=QuizResponse)
def get_quiz(quiz_id: int, db: Session = Depends(get_db)):
    """
    Get specific quiz by ID
    """
    try:
        entry = db.query(QuizEntry).filter(QuizEntry.id == quiz_id).first()
        
        if not entry:
            raise HTTPException(status_code=404, detail="Quiz not found")
        
        # Deserialize JSON
        quiz_data = json.loads(entry.quiz_data)
        quiz_output = QuizOutput(**quiz_data)
        
        return QuizResponse(
            id=entry.id,
            url=entry.url,
            title=quiz_output.title,
            summary=quiz_output.summary,
            key_entities=quiz_output.key_entities,
            questions=quiz_output.questions,
            date_generated=entry.date_generated
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch quiz: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)








