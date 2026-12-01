# wHACKIEST Commit AI & README Generator

wHACKIEST Commit AI & README Generator is a specialized developer tool designed to streamline version control and documentation workflows. Leveraging the power of Google's Gemini AI, it analyzes your staged Git changes, intelligently classifies them into custom developer categories, generates meaningful commit messages, and automatically crafts personalized project README files.

## Features

- **AI-Powered Staged Changes Analysis**: Inspects your staged Git changes to understand context and intent using the Gemini API.
- **Custom Developer Categorization**: Classifies commits into unique categories such as `whack`, `unbreak`, and `polish`.
- **Interactive Review Loop**: Review generated commit messages with options to Approve, Edit, or Reject before committing.
- **Git Hook Integration**: Easily integrate into your local Git workflow for seamless operation.
- **Repository Scanning**: Scans your codebase to understand project structure and content.
- **Automated README Generation**: Automatically creates personalized, context-aware `README.md` files for your repositories.

## Technologies & Languages

- **Language**: Python
- **AI & SDK**: Google GenAI SDK, Gemini API (`gemini-3.5-flash-lite`)
- **Version Control**: Git
- **Configuration**: Python-dotenv

## Installation Requirements

- Python
- A valid Gemini API key

## Installation

1. Clone the repository and navigate to the project directory.
2. Install the required dependencies:
   ```bash
   pip install google-genai python-dotenv
   ```
3. Configure your Gemini API key by creating a `.env` file in the root directory of your project:
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   ```

## Usage

1. Stage your changes using Git:
   ```bash
   git add .
   ```
2. Run the tool to analyze staged changes, generate an AI-powered commit message classified under your custom categories, and review the output interactively.
3. Utilize the README generation capabilities to automatically document your repository based on its analyzed contents.