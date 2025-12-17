# SHL Assessment Recommendation Engine

## Overview
This project is an intelligent recommendation system that suggests suitable SHL assessments based on a job description and job level.

It helps recruiters and hiring teams select the most relevant assessments aligned with role requirements.

---

## Features
- Job description–based recommendations
- Job-level filtering (Entry / Mid / Senior)
- NLP-based similarity scoring (TF-IDF + Cosine Similarity)
- REST API built using FastAPI
- Easy to extend assessment catalogue

---

## Architecture
Job Description → Text Cleaning → Skill Matching → Similarity Scoring → Ranked Assessments

---

## Tech Stack
- Python
- FastAPI
- Scikit-learn
- JSON

---

## How to Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
