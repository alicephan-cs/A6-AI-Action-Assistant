# AI Everyday Action Assistant

## Project Overview

AI Everyday Action Assistant is a local web application that
turns everyday messages into actionable tasks using a large
language model.

The application extracts tasks, deadlines and requirements.
Users can review, edit, confirm or discard the extracted
information before saving it to a personal task dashboard.

## Main Features

- AI-powered task extraction
- Deadline and requirement identification
- Editable AI-generated suggestions
- Human review and confirmation
- Persistent task storage
- Task editing and deletion
- Task completion and reopening

## Technologies Used

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| AI Model | Qwen2.5-1.5B |
| AI Integration | Ollama Local API |
| Dependency Management | uv |

## Application Workflow

Paste message → Extract tasks → Review and edit →
Confirm and save → Manage dashboard

## Installation and Setup

### Prerequisites

- Python (compatible with pyproject.toml)
- uv
- Ollama

### 1. Install project dependencies

```bash
uv sync
```

### 2. Download the AI model

```bash
ollama pull qwen2.5:1.5b
```

### 3. Start Ollama

If Ollama is not already running:

```bash
ollama serve
```

### 4. Run the application

In a separate terminal:

```bash
uv run python app.py
```

Open the following address in a browser:

http://127.0.0.1:5000

The SQLite database is created automatically.

## Testing

### Automated Database Tests

```bash
uv run python -m unittest discover -s tests -v
```

### AI Extraction Evaluation

Ensure Ollama is running before executing:

```bash
uv run python run_qa.py
```

The evaluation uses 15 sample messages with expected
tasks, deadlines and requirements.

## AI Evaluation Results

| Metric | Baseline Prompt | Revised Prompt |
|---|---:|---:|
| Fully correct | 6/15 | 4/15 |
| Partially correct | 4/15 | 4/15 |
| Failed | 5/15 | 7/15 |
| Passed structural validation | 14/15 | 15/15 |

The revised prompt improved structural validity but reduced
fully correct extraction. Therefore, the baseline prompt
was restored in the final implementation.

## Project Structure

```text
A6-AI-Action-Assistant/
├── app.py
├── extractor.py
├── database.py
├── run_qa.py
├── pyproject.toml
├── uv.lock
├── static/
├── templates/
├── tests/
├── documentation/
│   ├── artefacts/
│   ├── ai_collaboration_log.md
│   ├── development_notes.md
│   ├── reflection_notes.md
│   ├── qa_results.csv
│   ├── qa_baseline_results.csv
│   └── qa_improved_results.csv
└── README.md
```

## Development Evidence

The documentation directory contains development screenshots,
database test results, AI evaluation results, prompt versions
and notes documenting the development process.

## Limitations

The AI model may misunderstand instructions, invent tasks
or produce incorrect deadlines. A correctly formatted
response does not guarantee accurate information.

The application therefore requires human review before
saving AI-generated tasks.

## AI Collaboration

ChatGPT assisted with project planning, implementation,
prompt refinement, test design and evaluation.

Qwen, running locally through Ollama, performs task extraction
inside the application.

## Academic Context

Developed as an IAT 111 AI-Powered Final Project
at Simon Fraser University.
