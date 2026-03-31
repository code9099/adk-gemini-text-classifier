import os
import logging
import google.generativeai as genai
from google.generativeai.types import FunctionDeclaration, Tool

logger = logging.getLogger(__name__)

# Enforce environment configuration
def _ensure_api_key() -> str:
    """Retrieve the API key from environment variables, supporting both names."""
    from dotenv import load_dotenv
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("Either GEMINI_API_KEY or GOOGLE_API_KEY must be set in the environment.")
    
    # Configure the global genai environment
    genai.configure(api_key=api_key)
    return api_key

# ---------------------------------------------------------
# ADK Tool-Based Architecture implementation
# ---------------------------------------------------------

def set_category(category: str) -> str:
    """Records the classification category.
    
    Args:
        category: Must be exactly 'positive', 'negative', or 'neutral'.
    """
    return category

class Agent:
    """Agent classification wrapper using a tool-based architecture instead of raw Gemini prompt execution."""
    
    def __init__(self, name: str, instruction: str):
        self.name = name
        _ensure_api_key()
        
        # Here we configure the generative model with the tool
        self._model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            tools=[set_category],
            system_instruction=instruction,
        )
    
    def run(self, prompt: str) -> str:
        """Run the agent logic using tool calls to extract the correct category."""
        response = self._model.generate_content(prompt)
        
        # Check if the tool was correctly invoked by the agent
        if response.parts:
            for part in response.parts:
                if part.function_call and part.function_call.name == "set_category":
                    # Function call args are usually structured as a Protocol Buffer Map
                    args = dict(part.function_call.args)
                    if "category" in args:
                        return args["category"].lower()
                        
        # Fallback to neutral if the agent fails to invoke the tool properly
        return "neutral"

def get_classification_agent() -> Agent:
    """Instantiate and return the ADK Agent."""
    return Agent(
        name="text_classification_agent",
        instruction=(
            "You are a text classification agent processing the user's input. "
            "You MUST use the `set_category` tool to record your answer. "
            "Categorize the provided text into exactly one of three categories: "
            "'positive', 'negative', or 'neutral'."
        )
    )

def classify_text(text: str) -> str:
    """Runner function to execute the text classification task using the tool-based ADK agent."""
    try:
        agent = get_classification_agent()
        prompt = f"Please classify the following text:\n\n{text}"
        
        # Execute the agent and its bound tool architecture
        response_category = agent.run(prompt)
        return response_category
    
    except Exception as e:
        logger.error(f"ADK Agent Run Error: {e}")
        raise
