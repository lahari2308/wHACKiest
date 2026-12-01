# wHACKIEST Commit AI / README Generator

wHACKIEST Commit AI / README Generator is a developer tool powered by Google's Gemini AI designed to streamline version control and documentation workflows. It automatically classifies staged Git changes, generates meaningful commit messages with interactive review capabilities, integrates with Git hooks, and analyzes repositories to automatically generate comprehensive project documentation.

## Features

- **AI-Powered Commit Generation**: Analyzes staged Git changes using Gemini AI to understand modifications.
- **Custom Change Classification**: Categorizes code updates into distinct, expressive types:
  - `whack`
  - `unbreak`
  - `polish`
  - `brainwave`
  - `experiment`
  - `blueprint`
  - `scribble`
  - `tune`
  - `checkpoint`
- **Interactive Review Flow**: Review, edit, approve, or reject generated commit messages before they are finalized.
- **Git Hook Integration**: Enable seamless workflow automation directly inside your version control lifecycle.
- **Repository Metadata Extraction**: Scans repository files to understand project structure and context.
- **Automated README Generation**: Generates comprehensive, personalized `README.md` documentation based on deep repository analysis.

## Technologies & Languages

- **Language**: Python 3
- **AI / ML**: Google GenAI (`google-genai`)
- **Version Control**: Git & Git Hooks
- **Configuration**: `python-dotenv`

## Installation

### Prerequisites

- Python 3 installed on your system.
- A Gemini API key from Google.

### Setup Instructions

1. Clone or download the project repository.
2. Install the required Python dependencies:
   ```bash
   pip install google-genai python-dotenv
   ```
3. Create a `.env` file in the root directory of your project.
4. Add your Gemini API key to the `.env` file:
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```

## Usage

### Generating Commits

To analyze your staged changes and generate an AI-powered commit message using the interactive review flow:

1. Stage your changes using Git:
   ```bash
   git add <your-modified-files>
   ```
2. Run the commit generator tool to analyze changes, categorize them, and review/edit/approve the suggested message.

### Generating Documentation

To scan your repository, analyze project metadata, and automatically generate a personalized `README.md`:

- Run the repository analysis and documentation generation script provided by the tool to output comprehensive project documentation.

### Git Hook Integration

To integrate the tool directly into your Git workflow (such as pre-commit or prepare-commit-msg hooks), configure the tool to hook into your local `.git/hooks` directory according to your workflow setup requirements.