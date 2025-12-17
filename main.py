from fastapi import FastAPI
import json
from schemas import JobRequest
from recommendation_engine import recommend_assessments
from text_utils import clean_text
from genai_explainer import generate_genai_explanation

app = FastAPI(
    title="SHL Assessment Recommendation Engine",
    description="Recommends suitable SHL assessments based on job description and job level",
    version="1.0"
)

with open("shl_catalogue.json", "r") as file:
    assessments = json.load(file)

@app.post("/recommend")
def recommend(request: JobRequest):
    cleaned_description = clean_text(request.job_description)

    results = recommend_assessments(
        cleaned_description,
        request.job_level.lower(),
        assessments
    )

    recommendations = []
    for assessment, score in results:
        recommendations.append({
            "assessment_id": assessment["assessment_id"],
            "assessment_name": assessment["name"],
            "category": assessment["category"],
            "confidence_score": round(float(score), 2)
        })
        genai_explanation = generate_genai_explanation(
          request.job_description,
          recommendations
        )



    return {
        "job_level": request.job_level,
        "total_recommendations": len(recommendations),
        "recommendations": recommendations,
        "genai_explanation": genai_explanation
    }
