import networkx as nx


def analyze_risk(graph, disease=None, drug1=None, drug2=None, risk_factor=None):
    """
    Perform multi-hop reasoning on Knowledge Graph.
    Handles:
    - Risk analysis
    - Treatment suggestions
    - Drug interactions
    - Risk factors
    """

    insights = []

    # -------------------------
    # Disease-based reasoning
    # -------------------------
    if disease and disease in graph:
        for neighbor in graph.successors(disease):
            relation = graph[disease][neighbor]["relation"]
            insights.append(f"{disease} {relation} {neighbor}")

    # -------------------------
    # Drug-based reasoning
    # -------------------------
    if drug1 and drug1 in graph:
        for neighbor in graph.successors(drug1):
            relation = graph[drug1][neighbor]["relation"]
            insights.append(f"{drug1} {relation} {neighbor}")

    # -------------------------
    # Drug interaction
    # -------------------------
    if drug1 and drug2 and graph.has_edge(drug1, drug2):
        relation = graph[drug1][drug2]["relation"]
        insights.append(f"{drug1} {relation} {drug2}")

    # -------------------------
    # Risk factor reasoning
    # -------------------------
    if risk_factor and risk_factor in graph:
        for neighbor in graph.successors(risk_factor):
            relation = graph[risk_factor][neighbor]["relation"]
            insights.append(f"{risk_factor} {relation} {neighbor}")

    return insights


def get_relevant_subgraph(graph, entities):
    """
    Create subgraph including selected entities
    and their neighbors.
    """

    sub_nodes = set()

    for entity in entities:
        if entity in graph:
            sub_nodes.add(entity)
            sub_nodes.update(graph.successors(entity))
            sub_nodes.update(graph.predecessors(entity))

    return graph.subgraph(sub_nodes).copy()
