"""Skills analysis using LLM capabilities."""

from typing import List
from llm_client import LLMClient
import config


class SkillsAnalyzer:
    """Skills analysis with LLM-powered text evaluation and extraction."""

    def __init__(self, llm_client: LLMClient):
        if llm_client is None:
            raise ValueError("LLM client cannot be None")
        self.llm_client = llm_client

    def evaluate_coverage(self, summary_text: str, advanced_skills: List[str]) -> str:
        if not summary_text or not summary_text.strip():
            raise ValueError("Summary text cannot be empty")
        if not advanced_skills:
            raise ValueError("Advanced skills list cannot be empty")

        advanced_section = "\n".join(f"- {skill}" for skill in advanced_skills)
        user_prompt = config.USER_PROMPT_TEMPLATE.format(
            summary_text=summary_text,
            advanced_section=advanced_section
        )
        return self.llm_client.send_message(user_prompt, config.SYSTEM_PROMPT)
