
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# ==========================================
# 1. INITIALIZE GEMINI
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
GENERATOR_DIR = Path(__file__).resolve().parent

load_dotenv(PROJECT_ROOT / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


# ==========================================
# 2. LOAD PROJECT ANALYSIS
# ==========================================

def load_analysis():

    analysis_file = GENERATOR_DIR / "analysis.json"

    if not analysis_file.exists():
        raise FileNotFoundError(
            "analysis.json not found! Run analyzer.py first."
        )

    with open(analysis_file, "r", encoding="utf-8") as file:
        return json.load(file)


# ==========================================
# 3. READ EXISTING README
# ==========================================

def read_existing_readme():

    readme_path = PROJECT_ROOT / "README.md"

    if readme_path.exists():
        return readme_path.read_text(encoding="utf-8")

    return "No existing README found."


# ==========================================
# 4. GENERATE PERSONALIZED README
# ==========================================

def generate_readme(analysis, existing_readme):

    prompt = f"""
You are an expert technical documentation engineer.

Your task is to create a professional, personalized
README.md for a software project.

PROJECT ANALYSIS:

{json.dumps(analysis, indent=4)}

EXISTING README:

{existing_readme}

INSTRUCTIONS:

1. Create documentation based on the actual project.
2. Adapt the README structure to the project category.
3. Do not use a generic template.
4. Include a meaningful project overview.
5. Explain the actual functionalities.
6. Include technologies and programming languages.
7. Include installation instructions based on available evidence.
8. Include usage instructions where identifiable.
9. Preserve useful information from the existing README.
10. Do not invent features, commands, dependencies or technologies.
11. Remove outdated or duplicate information only when appropriate.

CATEGORY-SPECIFIC DOCUMENTATION:

For AI/ML projects:
Include models, datasets and evaluation metrics
when supported by repository evidence.

For Fintech projects:
Include financial use cases, transaction workflows
and security considerations when supported.

For Web Applications:
Include features, architecture, installation and usage.

For Developer Tools:
Include installation, commands, integrations
and developer usage examples.

For Mobile Applications:
Include platform support, features and setup.

OUTPUT RULES:

- Return ONLY Markdown content.
- Do not wrap the README in code fences.
- Use appropriate Markdown headings.
- Make the documentation clear and professional.
- Never invent missing information.

Generate the complete README now.
"""

    print("\nGenerating personalized README using Gemini...")

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    readme_content = response.text

    if not readme_content:
        raise ValueError("Gemini returned an empty README")

    return readme_content.strip()


# ==========================================
# 5. SAVE GENERATED README
# ==========================================

def save_readme(content):

    output_file = PROJECT_ROOT / "README.generated.md"

    output_file.write_text(
        content,
        encoding="utf-8"
    )

    print("\nREADME generated successfully!")

    print("Saved at:", output_file)


# ==========================================
# 6. MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    try:

        print("\n================================")
        print(" wHACKIEST README GENERATOR")
        print("================================")

        analysis = load_analysis()

        existing_readme = read_existing_readme()

        readme = generate_readme(
            analysis,
            existing_readme
        )

        save_readme(readme)

        print("\nREADME GENERATION COMPLETED!")

    except Exception as e:

        print("\nERROR OCCURRED:")
        print(e)
