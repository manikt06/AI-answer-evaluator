import os
import re
from scorer.grammar import grammar_and_spelling_score
from scorer.similarity import semantic_similarity
from scorer.scorer import final_score
from llama_cpp import Llama

from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import JSONResponse
from typing import List
import io
import numpy as np
# import easyocr
from PIL import Image
from surya.recognition import RecognitionPredictor
from surya.detection import DetectionPredictor

from scorer.scorer import evaluate_answer  # You’ll implement this
import logging
logging.basicConfig(level=logging.INFO)

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
MODEL_ANSWER_PATH = os.path.join(DATA_DIR, 'model_answer.txt')
LLM_MODEL_PATH = os.path.join(os.path.dirname(__file__), 'models', 'llama-2-7b-chat.Q4_K_M.gguf')  # Update if needed

# Load the Llama model once
llm = Llama(model_path=LLM_MODEL_PATH, n_ctx=2048, n_threads=4)

app = FastAPI()

# Add CORS middleware for frontend-backend integration
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Surya OCR predictors once
recognition_predictor = RecognitionPredictor()
detection_predictor = DetectionPredictor()

# Global variable to store the latest uploaded question sheet's questions and answers
LATEST_MODEL_QA = {"questions": [], "answers": [], "ocr_text": ""}

@app.post("/upload-question-sheet")
async def upload_question_sheet(file: UploadFile = File(...)):
    image_bytes = await file.read()
    # Convert bytes to PIL Image for Surya
    import io
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    predictions = recognition_predictor([image], det_predictor=detection_predictor)
    # predictions is a list of objects, one per image
    text_lines = []
    for page in predictions:
        for line in page.text_lines:
            text_lines.append(line.text)
    text = '\n'.join(text_lines)
    # Store the full text as the model answer
    global LATEST_MODEL_QA
    LATEST_MODEL_QA = {"questions": [], "answers": [text], "ocr_text": text}
    return {"questions": [], "answers": [text], "ocr_text": text}

@app.post("/upload-answer-sheets")
async def upload_answer_sheets(files: List[UploadFile] = File(...)):
    model_answers = LATEST_MODEL_QA["answers"]
    model_answer = model_answers[0] if model_answers else ""
    results = []
    for file in files:
        image_bytes = await file.read()
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        predictions = recognition_predictor([image], det_predictor=detection_predictor)
        text_lines = []
        for page in predictions:
            for line in page.text_lines:
                text_lines.append(line.text)
        text = '\n'.join(text_lines)
        # Log the extracted text
        logging.info(f"Extracted text for {file.filename}:\n{text}")
        eval_result = evaluate_answer(model_answer, text)
        logging.info(f"Student: {file.filename}, Model Answer: {model_answer}, Student Answer: {text}")
        logging.info(f"Semantic Similarity: {eval_result['semantic_similarity']}%, Spelling: {eval_result['spelling_score']}%, Grammar: {eval_result['grammar_score']}%, Overall: {eval_result['overall_score']}%")
        student_result = {
            "student": file.filename,
            "answers": [eval_result],
            "ocr_text": text
        }
        results.append(student_result)
    return results

# Example evaluation function (to be implemented in scorer/scorer.py)
# def evaluate_answer(model_answer, student_answer):
#     return {
#         "semantic_similarity": 85.2,
#         "spelling_score": 90.0,
#         "grammar_score": 95.0
#     }

def read_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read().strip()

def llm_local_score(prompt):
    output = llm(
        prompt,
        max_tokens=16,
        stop=["\n"],
        temperature=0.1,
    )
    text = output["choices"][0]["text"].strip()
    print("LLM raw output:", repr(text))  # Debug: see what the model returns
    # Try to extract a float from the output using regex
    match = re.search(r"([01](?:\.\d+)?)", text)
    if match:
        score = float(match.group(1))
        return max(0, min(1, score))
    # Try to extract any float
    match = re.search(r"(\d*\.\d+|\d+)", text)
    if match:
        score = float(match.group(1))
        if 0 <= score <= 1:
            return score
        elif 0 <= score <= 100:
            return score / 100
    return 0.0

def factual_alignment_score(model_answer, student_answer):
    prompt = (
        f"Given the following model answer and student answer, rate the factual correctness and alignment of the student answer on a scale from 0 to 1. "
        f"Return only a number between 0 and 1, with no explanation or extra text.\n"
        f"Model Answer: {model_answer}\n"
        f"Student Answer: {student_answer}"
    )
    return llm_local_score(prompt)

def explanation_quality_score(answer):
    prompt = (
        f"Evaluate the following answer for explanation quality (clarity, depth, coherence, logical flow, completeness) on a scale from 0 to 1. "
        f"Return only a number between 0 and 1, with no explanation or extra text.\n"
        f"Answer: {answer}"
    )
    return llm_local_score(prompt)

def parse_question_answer(text):
    # Expects format: Question: ...\nAnswer: ...
    question_match = re.search(r"Question:\s*(.*)", text)
    answer_match = re.search(r"Answer:\s*(.*)", text)
    question = question_match.group(1).strip() if question_match else ""
    answer = answer_match.group(1).strip() if answer_match else ""
    return question, answer

def main():
    model_qa = read_file(MODEL_ANSWER_PATH)
    question, model_answer = parse_question_answer(model_qa)
    if not question or not model_answer:
        print("Error: Could not parse question and answer from model_answer.txt.")
        return
    print(f"Question: {question}\n")
    user_answer = input("Your answer: ")
    print("\nEvaluating your answer...\n")
    grammar_score, spelling_score = grammar_and_spelling_score(user_answer)
    similarity = semantic_similarity(model_answer, user_answer)
    factual = factual_alignment_score(model_answer, user_answer)
    explanation = explanation_quality_score(user_answer)
    score = final_score(spelling_score, grammar_score, similarity, factual, explanation)
    print(f"  Spelling Score: {spelling_score*100:.2f}%")
    print(f"  Grammar Score: {grammar_score*100:.2f}%")
    print(f"  Semantic Similarity: {similarity*100:.2f}%")
    print(f"  Factual Alignment: {factual*100:.2f}%")
    print(f"  Explanation Quality: {explanation*100:.2f}%")
    print(f"  Final Score: {score:.2f}/100\n")

if __name__ == "__main__":
    main() 