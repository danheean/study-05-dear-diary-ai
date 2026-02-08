"""
AI service for emotion analysis and empathy response generation using OpenRouter API.
"""
import os
import logging
from typing import Tuple, Optional
import httpx
from dotenv import load_dotenv

# Load environment variables from parent directory
env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "..", ".env")
load_dotenv(dotenv_path=env_path)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# OpenRouter API configuration
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
TEXT_MODEL = os.getenv("TEXT_MODEL", "upstage/solar-pro-3:free")

# Emotion categories (in Korean)
EMOTION_CATEGORIES = [
    "행복", "슬픔", "불안", "분노", "좌절", "외로움", "감사",
    "흥분", "피곤", "압도됨", "자부심", "평화", "혼란", "희망"
]

# Crisis keywords for safety
CRISIS_KEYWORDS = ["자해", "자살", "죽고싶", "죽고 싶", "끝내고싶", "끝내고 싶"]


class AIService:
    """Service for AI-powered emotion analysis and empathy response generation."""

    def __init__(self):
        """Initialize AI service with API configuration."""
        if not OPENROUTER_API_KEY:
            raise ValueError("OPENROUTER_API_KEY not found in environment variables")

        self.api_key = OPENROUTER_API_KEY
        self.model = TEXT_MODEL
        self.timeout = 30.0  # 30 second timeout for free models (can be slow)

        logger.info(f"AIService initialized with model: {self.model}")

    async def analyze_entry(self, text: str) -> Tuple[str, str]:
        """
        Analyze diary entry and generate empathetic response.

        Args:
            text: User's diary entry text

        Returns:
            Tuple of (detected_emotion, ai_response)

        Raises:
            Exception: If API call fails or times out
        """
        try:
            # First, detect emotion
            emotion = await self._detect_emotion(text)
            logger.info(f"Detected emotion: {emotion}")

            # Then, generate empathetic response
            ai_response = await self._generate_empathy_response(text, emotion)
            logger.info(f"Generated response: {ai_response[:50]}...")

            # Check for crisis language and adjust response if needed
            if self._contains_crisis_keywords(text):
                ai_response = self._add_crisis_support(ai_response)
                logger.warning("Crisis keywords detected in entry")

            return emotion, ai_response

        except Exception as e:
            logger.error(f"Error in analyze_entry: {str(e)}")
            raise

    async def _detect_emotion(self, text: str) -> str:
        """
        Detect primary emotion from diary entry text.

        Args:
            text: User's diary entry text

        Returns:
            Detected emotion in Korean
        """
        prompt = f"""당신은 감정 분석 전문가입니다. 다음 일기 내용을 분석하고, 아래 감정 목록 중 가장 적합한 하나의 감정만 한국어로 응답하세요.

감정 목록: {", ".join(EMOTION_CATEGORIES)}

일기 내용: "{text}"

반드시 위 목록에 있는 감정 단어 하나만 응답하세요. 다른 설명은 하지 마세요."""

        try:
            response = await self._call_openrouter_api(
                prompt=prompt,
                temperature=0.3,  # Lower temperature for more consistent emotion detection
                max_tokens=10
            )

            # Extract and validate emotion
            emotion = response.strip()

            # Find closest match from emotion categories
            for category in EMOTION_CATEGORIES:
                if category in emotion:
                    return category

            # Default to first detected word or fallback to neutral
            return emotion if emotion in EMOTION_CATEGORIES else "평화"

        except Exception as e:
            logger.error(f"Error detecting emotion: {str(e)}")
            return "평화"  # Fallback emotion

    async def _generate_empathy_response(self, text: str, emotion: str) -> str:
        """
        Generate empathetic response based on text and detected emotion.

        Args:
            text: User's diary entry text
            emotion: Detected emotion

        Returns:
            AI-generated empathetic response in Korean
        """
        prompt = f"""당신은 따뜻하고 공감적인 일기 친구입니다. 사용자가 다음과 같은 일기를 작성했습니다: "{text}"

사용자는 {emotion}을(를) 느끼고 있습니다.

다음 지침을 따라 2-3문장으로 응답하세요:
1. 사용자의 감정을 인정하고 공감하세요
2. 따뜻하고 진심 어린 위로를 전하세요
3. 자연스럽고 대화하는 듯한 한국어를 사용하세요
4. 사용자가 요청하지 않으면 조언하지 마세요
5. 전문적이거나 임상적인 표현을 피하세요

응답은 한국어로만 작성하세요."""

        try:
            response = await self._call_openrouter_api(
                prompt=prompt,
                temperature=0.7,  # Higher temperature for more natural, varied responses
                max_tokens=150
            )

            return response.strip()

        except Exception as e:
            logger.error(f"Error generating empathy response: {str(e)}")
            # Fallback response
            return "당신의 감정을 나눠주셔서 감사합니다. 당신은 혼자가 아니에요. 항상 응원하고 있습니다."

    async def _call_openrouter_api(
        self,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 150
    ) -> str:
        """
        Make API call to OpenRouter.

        Args:
            prompt: The prompt to send to the API
            temperature: Sampling temperature (0.0-1.0)
            max_tokens: Maximum tokens to generate

        Returns:
            API response text

        Raises:
            Exception: If API call fails
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                response = await client.post(
                    OPENROUTER_API_URL,
                    headers=headers,
                    json=payload
                )
                response.raise_for_status()

                data = response.json()

                # Extract response from OpenRouter format
                if "choices" in data and len(data["choices"]) > 0:
                    message = data["choices"][0]["message"]
                    message_content = message.get("content", "")

                    # Handle reasoning models that put content in 'reasoning' field
                    if not message_content and "reasoning" in message:
                        message_content = message["reasoning"]
                        logger.info("Using reasoning field as model returned empty content")

                    # Handle reasoning_details array (some reasoning models)
                    if not message_content and "reasoning_details" in message:
                        reasoning_texts = [
                            detail.get("text", "")
                            for detail in message["reasoning_details"]
                            if detail.get("type") == "reasoning.text"
                        ]
                        if reasoning_texts:
                            message_content = " ".join(reasoning_texts)
                            logger.info("Using reasoning_details as model returned empty content")

                    # If still empty, raise error
                    if not message_content or not message_content.strip():
                        logger.error(f"Empty response from model. Full data: {data}")
                        raise ValueError("AI 모델이 빈 응답을 반환했습니다. 다른 모델을 시도해보세요.")

                    return message_content
                else:
                    raise ValueError("Invalid response format from OpenRouter API")

            except httpx.TimeoutException:
                logger.error("OpenRouter API request timed out")
                raise Exception("AI 서비스 응답 시간 초과")
            except httpx.HTTPStatusError as e:
                logger.error(f"OpenRouter API HTTP error: {e.response.status_code}")
                raise Exception(f"AI 서비스 오류: {e.response.status_code}")
            except Exception as e:
                logger.error(f"OpenRouter API call failed: {str(e)}")
                raise Exception("AI 서비스 호출 실패")

    def _contains_crisis_keywords(self, text: str) -> bool:
        """
        Check if text contains crisis-related keywords.

        Args:
            text: Text to check

        Returns:
            True if crisis keywords are found
        """
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in CRISIS_KEYWORDS)

    def _add_crisis_support(self, response: str) -> str:
        """
        Add crisis support information to response.

        Args:
            response: Original AI response

        Returns:
            Response with crisis support information added
        """
        crisis_message = (
            "\n\n만약 스스로를 해칠 생각이 드신다면, 전문가의 도움을 받아주세요. "
            "자살예방상담전화 1393 또는 정신건강위기상담전화 1577-0199로 연락하실 수 있습니다. "
            "당신은 혼자가 아니며, 도움을 받을 자격이 있습니다."
        )
        return response + crisis_message


# Global AI service instance
ai_service = AIService()
