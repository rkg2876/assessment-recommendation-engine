def generate_genai_explanation(job_description, recommended_assessments):
    """
    Simulates a GenAI explanation layer in a RAG pipeline.
    """

    if not recommended_assessments:
        return "No suitable assessments were found for the given job description."

    assessment_names = [
        rec["assessment_name"] for rec in recommended_assessments
    ]

    explanation = (
        "Using a Retrieval-Augmented Generation (RAG) approach, the system first "
        "retrieved relevant assessments from the product catalog by matching job "
        "requirements with assessment skill coverage. Based on this retrieval, "
        "the following assessments were recommended as they best evaluate the "
        "key competencies required for the role: "
        + ", ".join(assessment_names)
        + "."
    )

    return explanation
