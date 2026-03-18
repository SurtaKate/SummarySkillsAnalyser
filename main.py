"""Skills coverage evaluation CLI using LLM analysis."""

import sys
import config
from llm_client import LLMClient
from analyzer import SkillsAnalyzer
from openai import OpenAIError
from telescope_fetcher import TelescopeFetcher, TelescopeError

# UTF-8 encoding for Unicode characters on Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')


def print_separator():
    print("\n" + "=" * 80 + "\n")


def print_section_header(title: str):
    print(f"\n{'=' * 80}\n  {title}\n{'=' * 80}\n")


def fetch_from_telescope(user_id: str) -> tuple:
    print("Fetching data from Telescope...")
    print(f"User ID: {user_id}\nOpening browser for authentication...\n")

    fetcher = TelescopeFetcher(user_id)
    summary, skills = fetcher.fetch_all()

    print(f"✓ Skills summary retrieved ({len(summary)} characters)")
    print(f"✓ Advanced skills retrieved ({len(skills)} skills)\n")
    return summary, skills


def get_telescope_user_id() -> str:
    """Get Telescope User ID from console input."""
    print("\n" + "=" * 80)
    print("Enter Telescope User ID (19-digit number from profile URL)")
    print(f"Default: {config.DEFAULT_TELESCOPE_USER_ID}")
    print("Press Enter to use default or enter a new ID:")
    print("=" * 80)

    user_input = input("Telescope User ID: ").strip()

    if not user_input:
        print(f"Using default: {config.DEFAULT_TELESCOPE_USER_ID}\n")
        return config.DEFAULT_TELESCOPE_USER_ID

    if len(user_input) == 19 and user_input.isdigit():
        print(f"Using entered ID: {user_input}\n")
        return user_input
    else:
        print(f"⚠ Invalid format (must be 19 digits). Using default: {config.DEFAULT_TELESCOPE_USER_ID}\n")
        return config.DEFAULT_TELESCOPE_USER_ID


def get_data_source() -> tuple:
    if config.ENABLE_TELESCOPE:
        try:
            TELESCOPE_USER_ID = get_telescope_user_id()
            return fetch_from_telescope(TELESCOPE_USER_ID)
        except Exception as e:
            print(f"\n⚠ Telescope fetch failed: {str(e)}")
            print("⚠ Falling back to hardcoded test data...\n")
    else:
        print("Using hardcoded test data from config.py...\n")

    return config.SKILLS_SUMMARY, config.ADVANCED_SKILLS


def main():
    print("\n" + "*" * 80)
    print(f"  {config.APP_NAME} v{config.APP_VERSION}")
    print(f"  {config.APP_DESCRIPTION}")
    print("*" * 80 + "\n")

    try:
        print("Initializing LLM client...")
        llm_client = LLMClient(
            api_key=config.API_KEY,
            base_url=config.API_BASE_URL,
            model_name=config.MODEL_NAME,
            temperature=config.TEMPERATURE,
            max_tokens=config.MAX_TOKENS
        )
        print(f"✓ LLM client initialized (Model: {config.MODEL_NAME})")

        print("Initializing skills analyzer...")
        analyzer = SkillsAnalyzer(llm_client)
        print("✓ Skills analyzer initialized")
        print_separator()

        print_section_header("Loading Input Data")
        summary_text, advanced_skills = get_data_source()
        print("✓ Data loaded successfully\n")

        print_section_header("Input Data")
        print("SUMMARY TEXT:")
        print("-" * 80)
        print(summary_text)
        print("-" * 80)
        print(f"Length: {len(summary_text)} characters\n")

        print("ADVANCED SKILLS:")
        print(f"Count: {len(advanced_skills)}")
        for i, skill in enumerate(advanced_skills, 1):
            print(f"  {i}. {skill}")
        print_separator()

        print_section_header("Skills Coverage Evaluation")
        print("Analyzing coverage...\n")

        coverage_result = analyzer.evaluate_coverage(summary_text, advanced_skills)

        print("Coverage Evaluation Results:")
        print("=" * 80)
        print(coverage_result)
        print("=" * 80)

        print_separator()
        print("✓ Coverage evaluation completed successfully!")
        print(f"\nEvaluated {len(advanced_skills)} advanced skills against summary text")
        print_separator()

    except (ValueError, OpenAIError, RuntimeError) as e:
        print(f"\n❌ Error: {str(e)}")
        print("\nCheck your configuration in config.py and try again.")
        print_separator()
        return 1

    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        print_separator()
        return 1

    return 0


if __name__ == '__main__':
    # Run the main application
    exit_code = main()
    exit(exit_code)
