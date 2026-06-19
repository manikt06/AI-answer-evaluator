# AI Answer Sheet Evaluator

This project evaluates student answers against a model answer for grammar, spelling, semantic similarity, and overall correctness using AI models.

## Features
- Grammar and spelling check
- Semantic similarity to model answer
- Overall scoring
- OCR from image-based answer sheets (FastAPI backend)

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Place your model answer in `data/model_answer.txt` (format: Question: ...\nAnswer: ... for each Q/A pair).

## Usage
### CLI (text-based)
Run the main script:
```bash
python main.py
```

### API (image-based)
Run the FastAPI server:
```bash
uvicorn main:app --reload
```

#### Endpoints
- `POST /upload-question-sheet` — Upload a question sheet image, returns extracted questions and answers.
- `POST /upload-answer-sheets` — Upload multiple answer sheet images, returns evaluation for each answer (Semantic Similarity, Spelling Score, Grammar Score).

## How it works
- Checks grammar and spelling using LanguageTool
- Computes semantic similarity using Sentence Transformers
- Combines metrics into a final score for each answer
- Uses pytesseract for OCR from images

## Testing
- Modify the sample data files and run the script to see results. 