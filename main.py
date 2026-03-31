from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import logging
from dotenv import load_dotenv
load_dotenv()
from agent import classify_text

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI App
app = FastAPI(
    title="Text Classification AI Agent",
    description="A production-ready text classification API powered by Google Agent Development Kit (ADK) and Gemini.",
    version="1.0.0"
)

# Define request and response models
class ClassificationRequest(BaseModel):
    text: str

class ClassificationResponse(BaseModel):
    category: str

@app.post("/classify", response_model=ClassificationResponse)
async def classify_endpoint(request: ClassificationRequest):
    """
    Classify input text into 'positive', 'negative', or 'neutral'.
    """
    if not request.text or not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    
    try:
        logger.info(f"Classifying text: {request.text[:50]}...")
        # Invoke the ADK agent
        raw_category = classify_text(request.text)
        
        # Clean up the response from the LLM
        cleaned_category = raw_category.replace('"', '').replace("'", "").strip().lower()
        
        # Determine the final category
        if "positive" in cleaned_category:
            final_category = "positive"
        elif "negative" in cleaned_category:
            final_category = "negative"
        else:
            final_category = "neutral"
            
        logger.info(f"Classification result: {final_category}")
        return ClassificationResponse(category=final_category)
        
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        logger.error(f"Error classifying text: {e}")
        raise HTTPException(status_code=500, detail="Internal server error during classification.")

@app.get("/health")
async def health_check():
    """Health check endpoint for Cloud Run."""
    return {"status": "healthy"}