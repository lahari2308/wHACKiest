# wHACKIEST Commit AI & README Generator

wHACKIEST Commit AI & README Generator is a developer tool powered by the Google GenAI SDK that automates your Git workflow and documentation process. It analyzes your staged changes using Gemini AI, classifies them into expressive categories, generates meaningful commit messages with an interactive review workflow, and automatically generates comprehensive project documentation.

## Features

- **AI-Powered Commit Analysis**: Examines staged Git changes to understand code modifications.
- **Custom Commit Classification**: Categorizes your work into distinct tags: `whack`, `unbreak`, `polish`, `brainwave`, `experiment`, `blueprint`, `scribble`, `tune`, and `checkpoint`.
- **Intelligent Message Generation**: Produces concise, context-aware commit descriptions.
- **Interactive Review Workflow**: Review, edit, and approve AI-generated commit messages before applying them.
- **Git Hook Integration**: Streamline your version control pipeline with automated Git hooks.
- **Repository Scanning**: Reads project contents and structure to perform deep code analysis.
- **Automated README Generation**: Leverages Gemini AI to build personalized, project-specific README files based on your repository contents.

## Technologies & Languages

- **Language**: Python
- **AI/ML SDK**: Google GenAI SDK
- **Version Control**: Git
- **Configuration**: Python Dotenv

## Installation

Ensure you have Python 3 and Git installed on your system before proceeding.

1. Clone the repository and navigate to the project directory.
2. Install the required dependencies:
   ```bash
   pip install google-genai python-dotenv
   ```
3. Configure your environment variables by creating a `.env` file in the root directory and adding your Gemini API key:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

## Usage

### Generating Commits

1. Stage your changes using Git:
   ```bash
   git add .
   ```
2. Run the tool to analyze your staged changes, classify the work, and prompt you with an interactive review workflow to approve or edit the generated commit message.

### Generating Documentation

Run the README generator component to scan your repository contents and automatically produce a personalized, AI-driven `README.md` for your project.