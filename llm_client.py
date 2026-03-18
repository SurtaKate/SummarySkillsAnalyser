"""LLM Client wrapper for OpenAI API communication."""

from openai import OpenAI, OpenAIError
from typing import Optional
import config


class LLMClient:
    """Wrapper for OpenAI API interaction with EPAM DIAL proxy support."""

    def __init__(
        self,
        api_key: str,
        base_url: str = config.API_BASE_URL,
        model_name: str = config.MODEL_NAME,
        temperature: float = config.TEMPERATURE,
        max_tokens: int = config.MAX_TOKENS
    ):
        if not api_key:
            raise ValueError("API key cannot be empty")

        self.model_name = model_name
        dial_base_url = f"{base_url}/openai/deployments/{model_name}"

        self.client = OpenAI(
            api_key=api_key,
            base_url=dial_base_url,
            default_headers={"Api-Key": api_key}
        )
        self.temperature = temperature
        self.max_tokens = max_tokens

    def send_message(self, user_input: str, system_prompt: Optional[str] = None) -> str:
        if not user_input or not user_input.strip():
            raise ValueError("User input cannot be empty")

        try:
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": user_input})

            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            return response.choices[0].message.content.strip()

        except OpenAIError as e:
            raise OpenAIError(f"LLM API error: {str(e)}")
        except Exception as e:
            raise RuntimeError(f"Unexpected error: {str(e)}")

