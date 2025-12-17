# SHL Assessment Recommendation Engine

## Overview
This project is an intelligent recommendation system that suggests suitable SHL assessments based on a job description and job level.

It helps recruiters and hiring teams select the most relevant assessments aligned with role requirements.
## GenAI & RAG Design

This solution follows a Retrieval-Augmented Generation (RAG) architecture.
Relevant assessments are first retrieved from the SHL-style product catalog using
NLP-based similarity matching (TF-IDF + cosine similarity).

A GenAI-style explanation layer then generates human-readable reasoning explaining
why the recommended assessments best match the job requirements.

This design demonstrates how generative AI can be combined with structured
enterprise data to support intelligent hiring decisions.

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
