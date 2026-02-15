def hybrid_search(query, vectorstore, bm25_ranker, k=5):

    vector_results = vectorstore.similarity_search_with_score(query, k=k)
    bm25_results = bm25_ranker.get_top_k(query, k=k)

    hybrid_results = []

    for doc, v_score in vector_results:
        hybrid_score = 0.7 * (1 / (1 + v_score))
        hybrid_results.append((doc, hybrid_score))

    for doc, b_score in bm25_results:
        hybrid_score = 0.3 * b_score
        hybrid_results.append((doc, hybrid_score))

    hybrid_results = sorted(hybrid_results, key=lambda x: x[1], reverse=True)

    return hybrid_results[:k]
