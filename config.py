
APP_NAME = "SummarySkillsAnalyser"
APP_VERSION = "0.1.0"
APP_DESCRIPTION = "AI-powered skills analysis using LLM"

API_KEY = ""
API_BASE_URL = "https://ai-proxy.lab.epam.com"
MODEL_NAME = "gpt-4"
TEMPERATURE = 0.6
MAX_TOKENS = 2500

# 19-digit number from Telescope profile URL
DEFAULT_TELESCOPE_USER_ID = ""
ENABLE_TELESCOPE = True

SYSTEM_PROMPT = """Analyze candidate summaries and evaluate how well they demonstrate listed skills.
For each skill, rate the coverage as "fully covered," "partially covered," or "not covered," and provide a brief justification from the text.
Present your findings in a table with columns: Skill, Coverage, and Evidence.
At the end, provide percentage conformity assessment and a brief conclusion whether the summary is really based on the stated skills."""

USER_PROMPT_TEMPLATE = """Analyze the following candidate summary and evaluate how well it demonstrates the listed advanced skills.

**CANDIDATE SUMMARY:**
{summary_text}

**ADVANCED SKILLS:**
{advanced_section}"""

SKILLS_SUMMARY = """
⚙️ Functional & System Testing Expertise – Deep experience in functional, regression, smoke, sanity, and system testing across e-commerce and digital marketing platforms. Skilled in identifying defects and ensuring feature integrity in complex environments, including integration testing for SAP Hybris, Adobe Experience Manager (AEM), and Salesforce Commerce Cloud (SFCC).

🛠️ Automated Testing & API Proficiency – Advanced skills in automated testing using tools like Selenium, Appium, and Robot Framework, with strong API testing experience in Postman and SoapUI. Familiar with CI/CD pipelines, Git version control, and test automation frameworks for efficient test execution.

📈 Agile & Quality Assurance Management – Solid understanding of Agile methodologies (Scrum, Kanban) and experience working in cross-functional teams. Proficient in defect tracking and project management using JIRA and Confluence, ensuring timely delivery of high-quality software releases.

📄 Test Documentation & Reporting – Proficient in developing comprehensive test plans, test cases, and test strategies, as well as generating detailed bug reports and test summary reports. Experienced in maintaining clear documentation that supports quality assurance processes and stakeholder communication.

💡 Problem Solving & Troubleshooting – Demonstrated aptitude for problem-solving, analytical thinking, and root cause analysis. Capable of quickly diagnosing issues, proposing effective solutions, and collaborating with development teams to resolve complex technical challenges in fast-paced environments.
"""

ADVANCED_SKILLS = [
    "Software Testing",
    "Testing Strategy",
    "Test planning & reporting",
    "Functional Testing",
    "Regression Testing",
    "Smoke Testing",
    "Sanity Testing",
    "System Testing",
    "Integration Testing",
    "User Acceptance Testing (UAT)",
    "Agile Methodologies",
    "Scrum",
    "Kanban",
    "Cross-functional Team Collaboration",
    "Defect Tracking & Management",
    "Bug Reporting",
    "JIRA",
    "Confluence",
    "Test Case Development",
    "Test Documentation",
    "Quality Assurance (QA)",
    "Problem Solving",
    "Analytical Thinking",
    "Root Cause Analysis",
    "Troubleshooting",
    "Stakeholder Communication",
    "Team Collaboration",
    "Time Management",
    "Attention to Detail",
    "Continuous Learning"
]
