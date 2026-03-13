"""
LLM Quiz Generator using Groq API with Retry Logic and Timeout Handling
"""
import os
import json
import time
from groq import Groq, APITimeoutError, APIConnectionError
from models import QuizOutput
from dotenv import load_dotenv

load_dotenv()

class GroqQuizGenerator:
    """Quiz generator using Groq API with retry logic"""

    def __init__(self):
        print("[GroqQuizGenerator] Initializing...")
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY not found in .env file")

        print(f"[GroqQuizGenerator] API Key found: {api_key[:20]}...")

        # Create client with longer timeout
        self.client = Groq(
            api_key=api_key,
            timeout=60.0  # 60 second timeout
        )
        self.model = "llama-3.3-70b-versatile"
        print(f"[GroqQuizGenerator] ✓ Initialized with model: {self.model}")

    def generate_quiz(self, title: str, content: str, max_retries: int = 3) -> QuizOutput:
        """
        Generate quiz with retry logic

        Args:
            title: Article title
            content: Article content
            max_retries: Number of retry attempts
        """
        print(f"\n[GroqQuizGenerator] === GENERATING QUIZ ===")
        print(f"[GroqQuizGenerator] Title: {title}")
        print(f"[GroqQuizGenerator] Content length: {len(content)} chars")

        # Aggressively truncate content to avoid timeouts
        # Shorter content = faster response
        max_chars = 5000  # Reduced from 8000
        if len(content) > max_chars:
            content = content[:max_chars]
            print(f"[GroqQuizGenerator] Content truncated to {max_chars} chars")

        # Try with retries
        for attempt in range(max_retries):
            try:
                print(f"[GroqQuizGenerator] Attempt {attempt + 1}/{max_retries}")
                return self._generate_quiz_attempt(title, content)

            except APITimeoutError as e:
                print(f"[GroqQuizGenerator] ⚠️ Timeout on attempt {attempt + 1}")
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt  # Exponential backoff: 1s, 2s, 4s
                    print(f"[GroqQuizGenerator] Waiting {wait_time}s before retry...")
                    time.sleep(wait_time)
                else:
                    raise ValueError("API timeout after multiple retries. Try a shorter article.")

            except APIConnectionError as e:
                print(f"[GroqQuizGenerator] ⚠️ Connection error on attempt {attempt + 1}")
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt
                    print(f"[GroqQuizGenerator] Waiting {wait_time}s before retry...")
                    time.sleep(wait_time)
                else:
                    raise ValueError("Connection error. Check your internet connection.")

            except Exception as e:
                print(f"[GroqQuizGenerator] ✗ Error: {e}")
                if "deadline" in str(e).lower() or "504" in str(e):
                    if attempt < max_retries - 1:
                        wait_time = 2 ** attempt
                        print(f"[GroqQuizGenerator] Deadline exceeded, waiting {wait_time}s...")
                        time.sleep(wait_time)
                    else:
                        raise ValueError("Request deadline exceeded. Try a shorter article.")
                else:
                    raise

    def _generate_quiz_attempt(self, title: str, content: str) -> QuizOutput:
        """Single attempt to generate quiz"""

        # Simplified, more concise prompt
        prompt = f"""Create a quiz about "{title}". Return ONLY valid JSON:

{{
    "title": "{title}",
    "summary": "2-3 sentence summary",
    "key_entities": ["Entity1", "Entity2", "Entity3", "Entity4", "Entity5"],
    "questions": [
        {{"question": "Q?", "options": ["A", "B", "C", "D"], "answer": "A"}}
    ]
}}

Content:
{content}

Generate 6 questions. Answer must match an option exactly."""

        print("[GroqQuizGenerator] Calling Groq API...")

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": "You generate quiz JSON. Be fast and concise."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=3000,  # Reduced from 4096 for faster response
            top_p=1
        )

        print("[GroqQuizGenerator] ✓ Received response from Groq")

        content = response.choices[0].message.content.strip()

        # Clean markdown
        if content.startswith("```json"):
            content = content[7:]
        elif content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
        content = content.strip()

        # Parse JSON
        try:
            quiz_data = json.loads(content)
            print("[GroqQuizGenerator] ✓ JSON parsed successfully")
        except json.JSONDecodeError as e:
            print(f"[GroqQuizGenerator] ✗ JSON parse error: {e}")
            print(f"[GroqQuizGenerator] Raw response: {content[:300]}")
            raise ValueError(f"Invalid JSON from API: {e}")

        # Validate structure
        required_keys = ["title", "summary", "key_entities", "questions"]
        for key in required_keys:
            if key not in quiz_data:
                raise ValueError(f"Missing required key: {key}")

        if not quiz_data["questions"]:
            raise ValueError("No questions generated")

        # Fix answer mismatches
        for i, q in enumerate(quiz_data["questions"]):
            if "answer" not in q or "options" not in q:
                raise ValueError(f"Question {i+1} missing answer or options")

            if q["answer"] not in q["options"]:
                print(f"[GroqQuizGenerator] Warning: Q{i+1} answer mismatch, fixing...")
                q["answer"] = q["options"][0]

        # Convert to Pydantic model
        quiz_output = QuizOutput(**quiz_data)

        print(f"[GroqQuizGenerator] ✓ SUCCESS! Generated {len(quiz_data['questions'])} questions")
        print(f"[GroqQuizGenerator] === QUIZ GENERATION COMPLETE ===\n")

        return quiz_output


# Backup: Fallback to simpler model if main model times out
class GroqQuizGeneratorFallback(GroqQuizGenerator):
    """Fallback generator using faster but simpler model"""

    def __init__(self):
        super().__init__()
        self.model = "llama-3.1-8b-instant"  # Faster, smaller model
        print(f"[GroqQuizGenerator] Using fallback model: {self.model}")
        






        