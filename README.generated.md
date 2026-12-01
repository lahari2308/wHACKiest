# wHACKIEST REPOSITORY ANALYZER / wHACKIEST AUTOMATIC COMMIT AI

An AI-powered developer tool designed to streamline version control and repository documentation by leveraging the Gemini API. It automatically classifies staged Git changes to generate meaningful commit messages and scans repository files to produce structured project analysis data.

## Features

- **Automated Commit Generation**: Retrieves staged Git changes via subprocess and uses Gemini AI to classify and generate contextual commit messages.
- **Interactive CLI Interface**: Review, approve, edit, or reject AI-generated commit messages before applying them.
- **Git Hook Integration**: Supports automated integration into your Git workflow.
- **Repository Scanning**: Recursively scans and reads repository files while intelligently respecting ignored directories and files.
- **Structured Project Analysis**: Analyzes entire project repositories to output comprehensive structured JSON data.

## Technologies & Languages

- **Language**: Python
- **AI & SDK**: Gemini API, Google GenAI SDK
- **Version Control**: Git

## Installation

### Prerequisites

- Python installed on your system.
- A valid Gemini API key.

### Setup Instructions

1. Clone the repository and navigate to the project directory.
2. Install the required dependencies:
   ```bash
   pip install google-genai python-dotenv
   ```
3. Configure your Gemini API key by creating a `.env` file in the root directory of the project and adding your credentials:
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   ```

## Usage

### Generating Automatic Commits

1. Stage your changes using Git:
   ```bash
   git add <your-files>
   ```
2. Run the tool to analyze staged changes and generate a commit message.
3. Use the interactive CLI prompts to review, edit, approve, or reject the AI-generated message.

### Analyzing a Repository

Execute the repository scanning module to read project files and export structured JSON analysis data regarding your codebase.