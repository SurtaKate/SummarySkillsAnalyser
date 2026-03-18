# SummarySkillsAnalyser

AI-powered skills coverage analysis tool that evaluates how well professional summaries demonstrate listed skills using Large Language Models (LLM).

## Overview

SummarySkillsAnalyser is a Python CLI application that analyzes professional skills summaries and evaluates their coverage against a list of advanced skills. The tool uses LLM capabilities to provide detailed insights into which skills are demonstrated in the text and to what extent.

### Key Features

- **Skills Coverage Evaluation** - Analyzes how well a summary text demonstrates specific skills
- **Automated Data Fetching** - Can automatically retrieve data from EPAM Telescope profiles
- **Fallback Mode** - Uses hardcoded test data when Telescope is unavailable
- **Detailed Reporting** - Provides coverage ratings (fully/partially/not covered) with evidence
- **LLM-Powered Analysis** - Leverages GPT-4 through EPAM AI Proxy for intelligent evaluation

## Requirements

- Python 3.8 or higher
- Valid EPAM AI Proxy API key (DIAL format)
- EPAM Telescope User ID (19 digits) 

## Installation

### 1. Create Virtual Environment

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Unix/macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration

Edit `config.py` before running the application:

### Required Configuration

```python
# API Configuration
API_KEY = "your-dial-api-key-here"  # Get from EPAM AI Support
API_BASE_URL = "https://ai-proxy.lab.epam.com"
MODEL_NAME = "gpt-4"

# Telescope Configuration
DEFAULT_TELESCOPE_USER_ID = "USER_ID"  # Your 19-digit ID
ENABLE_TELESCOPE = True  # Set to False to use hardcoded data only
```

### API Key Setup

1. Request an API key from [EPAM AI Support](https://support.epam.com/ess?id=sc_cat_item&table=sc_cat_item&sys_id=910603f1c3789e907509583bb001310c)
2. Copy the DIAL API key (format: `dial-*`)
3. Paste it into `config.py` as the value for `API_KEY`

### Telescope User ID Setup

Your Telescope User ID is a 19-digit number found in your profile URL:

1. Log in to [EPAM Telescope](https://next.telescope.epam.com/)
2. Navigate to your profile's Skills page
3. Look at the URL: `https://next.telescope.epam.com/telescope/profile?p=%2Fembedded%2Fpeople%2Fprofile%2F{user_id}%2Fskills%3Fview%3Dtree%26expanded%3Dtrue%26level%3DAdvanced`
4. Extract the 19-digit number
5. Update `DEFAULT_TELESCOPE_USER_ID` in `config.py`

## Usage

### Running the Application

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Unix/macOS

# Run the analyzer
python main.py
```

### Data Source Options

#### Option 1: Telescope Live Data (Default)

When `ENABLE_TELESCOPE = True`:

1. Application opens Chrome browser automatically
2. You manually log in to Telescope via EPAM SSO
3. Application waits up to 3 minutes for authentication
4. Skills summary and advanced skills are extracted from your profile
5. Browser closes automatically
6. Analysis proceeds with real data

If fetching fails, the application automatically falls back to hardcoded test data.

#### Option 2: Hardcoded Test Data

Set `ENABLE_TELESCOPE = False` in `config.py` to use sample data for testing without Telescope authentication.

### Interactive User ID Input

When running with Telescope enabled, the application will prompt you to:
- Use the default User ID from `config.py`
- Enter a different 19-digit User ID
- Validate the format automatically

### Output

The application provides:
- **Coverage Evaluation Table** - Skill-by-skill analysis with coverage ratings
- **Evidence Extraction** - Specific text snippets demonstrating each skill
- **Conformity Percentage** - Overall alignment score
- **Summary Conclusion** - Assessment of whether the summary matches stated skills

## Project Structure

```
SummarySkillsAnalyser/
├── main.py                 # CLI orchestration and entry point
├── analyzer.py             # Skills analysis business logic
├── llm_client.py          # LLM API wrapper (OpenAI-compatible)
├── telescope_fetcher.py   # Web scraping for Telescope data
├── config.py              # Configuration and settings
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Architecture

The application uses a modular architecture with dependency injection:

- **config.py** - Single source of truth for all settings
- **llm_client.py** - Abstracts LLM communication (OpenAI API)
- **analyzer.py** - Business logic for skills coverage evaluation
- **telescope_fetcher.py** - Optional Selenium-based web scraping
- **main.py** - Orchestrates components and manages CLI flow

## Troubleshooting

### Authentication Errors

```
Error: Invalid API key
```
- Verify your API key in `config.py` is in DIAL format (`dial-*`)
- Request a new key if expired

### Telescope Fetch Failures

```
Telescope fetch failed: [error message]
Falling back to hardcoded test data...
```
- This is expected behavior when Telescope is unavailable
- Application continues with test data automatically
- Check your User ID format (must be exactly 19 digits)
- Ensure Selenium dependencies are installed

### Browser Issues

```
ChromeDriver not found
```
- Selenium dependencies missing
- Run: `pip install selenium webdriver-manager`
- Or disable Telescope: `ENABLE_TELESCOPE = False`

### Model Errors

```
Error: Model not found
```
- Verify `MODEL_NAME` in `config.py` matches available models
- Default: `gpt-4`
- Check EPAM AI Proxy documentation for available models

## Disabling Telescope Integration

To run without Selenium dependencies:

1. Set `ENABLE_TELESCOPE = False` in `config.py`
2. Optionally uninstall: `pip uninstall selenium webdriver-manager`
3. Application uses hardcoded test data only

## TODO

- [ ] **API Key Required** - Request DIAL API key from [EPAM AI Support](https://support.epam.com/ess?id=sc_cat_item&table=sc_cat_item&sys_id=910603f1c3789e907509583bb001310c)
- [ ] **Telescope User ID Required** - 19-digit number from profile URL (format: `4060741400008092031`)
- [ ] Add support for multiple LLM providers (Anthropic, Azure OpenAI)
- [ ] Implement batch processing from files (TXT, PDF, DOCX)
- [ ] Add conversation history tracking for multi-turn analysis
- [ ] Create unit tests for analyzer and LLM client modules
- [ ] Add CLI argument parsing (Click/Typer framework)
- [ ] Export results to JSON, CSV, or PDF formats
- [ ] Add logging configuration for debugging and audit trails

## License

Internal EPAM tool - Not licensed for external distribution.

## Support

For issues or questions:
- API Access: [EPAM AI Support](https://support.epam.com/ess?id=sc_cat_item&table=sc_cat_item&sys_id=910603f1c3789e907509583bb001310c)
- Technical Issues: Contact your development team or project lead

---

**Version:** 0.1.0
**Last Updated:** March 2026
