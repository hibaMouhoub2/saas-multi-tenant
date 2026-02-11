import unicodedata
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# nettoyer accents
def normalize_text(text: str):
    text = text.lower()
    text = unicodedata.normalize("NFKD", text)
    text = "".join([c for c in text if not unicodedata.combining(c)])
    return text


def search_answer(question: str, documents: list):
    try:
        # filtrer docs vides
        clean_docs = [doc for doc in documents if doc["content"].strip() != ""]

        if not clean_docs:
            return None

        # normaliser textes (accents)
        texts = [normalize_text(doc["content"]) for doc in clean_docs]
        normalized_question = normalize_text(question)

        # TF-IDF vectorization (AI search)
        vectorizer = TfidfVectorizer()
        doc_vectors = vectorizer.fit_transform(texts)

        question_vector = vectorizer.transform([normalized_question])

        similarities = cosine_similarity(question_vector, doc_vectors)[0]

        best_index = similarities.argmax()
        best_score = similarities[best_index]

        # seuil minimum pour éviter réponses fausses
        if best_score < 0.08:
            return None

        best_doc = clean_docs[best_index]

        return {
            "answer": best_doc["content"][:500],
            "source": best_doc["filename"],
            "confidence": float(best_score)
        }

    except Exception as e:
        print("SEARCH ERROR:", e)
        return None
