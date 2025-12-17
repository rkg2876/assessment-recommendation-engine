from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def recommend_assessments(job_text, job_level, assessments, top_n=5):
    documents = [job_text]
    filtered_assessments = []

    for assessment in assessments:
        if job_level in assessment["job_levels"]:
            filtered_assessments.append(assessment)
            documents.append(" ".join(assessment["skills"]))

    if not filtered_assessments:
        return []

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity_scores = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    )[0]

    ranked = sorted(
        zip(filtered_assessments, similarity_scores),
        key=lambda x: x[1],
        reverse=True
    )

    return ranked[:top_n]
