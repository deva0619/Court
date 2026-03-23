import numpy as np
import networkx as nx
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

def lexsum_summary(original_sentences, cleaned_sentences, summary_size=5):

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(cleaned_sentences)

    similarity_matrix = cosine_similarity(tfidf_matrix)

    graph = nx.from_numpy_array(similarity_matrix)
    scores = nx.pagerank(graph)

    ranked_sentences = sorted(
        ((scores[i], s) for i, s in enumerate(original_sentences)),
        reverse=True
    )

    summary = [sentence for score, sentence in ranked_sentences[:summary_size]]

    return summary
