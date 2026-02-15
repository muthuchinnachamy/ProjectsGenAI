def build_context(hybrid_results, graph_results):
    """
    Combine hybrid retrieval results and graph insights
    into structured LLM context.
    """

    context = "=== CLINICAL RETRIEVAL EVIDENCE ===\n\n"

    for idx, (doc, score) in enumerate(hybrid_results):
        context += f"[Chunk {idx+1} | Hybrid Score: {round(score, 4)}]\n"
        context += doc.page_content + "\n\n"

    context += "\n=== KNOWLEDGE GRAPH INSIGHTS ===\n\n"

    if graph_results:
        for insight in graph_results:
            context += f"- {insight}\n"
    else:
        context += "No structural risks detected.\n"

    return context
