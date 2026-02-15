import networkx as nx


def build_graph():
    """
    Build Clinical Knowledge Graph
    Nodes:
        - Disease
        - Drug
        - Condition
        - RiskFactor
    Edges:
        - increases_risk
        - causes
        - interaction
        - contraindicated_if
        - has_risk_factor
    """

    G = nx.DiGraph()

    # ----------------------------
    # Diseases
    # ----------------------------
    diseases = [
        "Diabetes",
        "Hypertension"
    ]

    for disease in diseases:
        G.add_node(disease, type="Disease")

    # ----------------------------
    # Conditions
    # ----------------------------
    conditions = [
        "Kidney Dysfunction",
        "Lactic Acidosis",
        "Cardiovascular Risk"
    ]

    for condition in conditions:
        G.add_node(condition, type="Condition")

    # ----------------------------
    # Drugs
    # ----------------------------
    drugs = [
        "Metformin",
        "Ibuprofen",
        "Aspirin"
    ]

    for drug in drugs:
        G.add_node(drug, type="Drug")

    # ----------------------------
    # Risk Factors
    # ----------------------------
    risk_factors = [
        "Age > 60",
        "Chronic Kidney Disease"
    ]

    for risk in risk_factors:
        G.add_node(risk, type="RiskFactor")

    # ----------------------------
    # Relationships
    # ----------------------------

    # Disease → Condition
    G.add_edge("Diabetes", "Kidney Dysfunction", relation="increases_risk")
    G.add_edge("Hypertension", "Cardiovascular Risk", relation="increases_risk")

    # Drug → Condition
    G.add_edge("Ibuprofen", "Kidney Dysfunction", relation="causes")
    G.add_edge("Metformin", "Lactic Acidosis", relation="may_cause")

    # Drug Interactions
    G.add_edge("Metformin", "Ibuprofen", relation="interaction")

    # Contraindications
    G.add_edge("Metformin", "Kidney Dysfunction", relation="contraindicated_if")

    # Risk Factors
    G.add_edge("Age > 60", "Kidney Dysfunction", relation="increases_risk")
    G.add_edge("Chronic Kidney Disease", "Kidney Dysfunction", relation="increases_risk")

    # Treatment recommendations
    G.add_edge("Diabetes", "Metformin", relation="treated_with")
    G.add_edge("Hypertension", "Aspirin", relation="treated_with")


    return G
