# app.py
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
from generate_questions import get_questions

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request model
class QuizRequest(BaseModel):
    answers: list
    domain: str


# ---------------------------------------------------------
# GET QUIZ (with exp & past experience)
# ---------------------------------------------------------
@app.get("/get-quiz/{domain}")
def get_quiz(domain: str, exp: str, past: str):
    questions = get_questions(domain, exp, past)

    return {
        "domain": domain,
        "total_questions": len(questions),
        "questions": questions
    }


# ---------------------------------------------------------
# ANALYZE QUIZ
# ---------------------------------------------------------
@app.post("/analyze-quiz")
def analyze_quiz(data: QuizRequest):
    answers = data.answers

    arr = np.array(answers)
    score = int((np.sum(arr) / len(arr)) * 100)

    if score >= 80:
        level = "Advanced"
    elif score >= 55:
        level = "Intermediate"
        pass
    else:
        level = "Beginner"

    if level == "Beginner":
        strengths = ["Basic Awareness"]
        weaknesses = ["Core Fundamentals"]
    elif level == "Intermediate":
        strengths = ["Core Fundamentals", "Problem Solving"]
        weaknesses = ["Advanced Concepts"]
    else:
        strengths = ["Strong Fundamentals", "Advanced Concepts"]
        weaknesses = ["Minor Gaps"]

    return {
        "score": score,
        "level": level,
        "strengths": strengths,
        "weaknesses": weaknesses
    }
