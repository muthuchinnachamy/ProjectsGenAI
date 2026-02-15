import streamlit as st
from utils.entity_extractor import extract_entities


# -----------------------------
# RAG Imports
# -----------------------------
from rag.document_loader import load_documents
from rag.chunking import split_documents
from rag.vector_store import create_vectorstore
from rag.bm25_ranker import BM25Ranker
from rag.hybrid_retriever import hybrid_search

# -----------------------------
# Knowledge Graph Imports
# -----------------------------
from knowledge_graph.kg_builder import build_graph
from knowledge_graph.kg_query import analyze_risk, get_relevant_subgraph
from knowledge_graph.graph_visualizer import visualize_graph

# -----------------------------
# LLM
# -----------------------------
from llm.llm_engine import get_llm
from utils.context_builder import build_context


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(page_title="Healthcare Clinical Risk Intelligence Engine", layout="wide")

st.title("🏥 Healthcare Clinical Risk Intelligence Engine")
st.markdown("Hybrid RAG + BM25 + Knowledge Graph + Low-Cost LLM")

# =====================================================
# INITIALIZATION (LOAD ONLY ONCE)
# =====================================================

if "initialized" not in st.session_state:

    with st.spinner("🔄 Loading Clinical Knowledge Base..."):

        # 1️⃣ Load Documents
        documents = load_documents()

        # 2️⃣ Chunk Documents
        chunks = split_documents(documents)

        # 3️⃣ Create Vector Store
        vectorstore = create_vectorstore(chunks)

        # 4️⃣ Initialize BM25
        bm25_ranker = BM25Ranker(chunks)

        # 5️⃣ Build Knowledge Graph
        graph = build_graph()

        # 6️⃣ Load LLM
        llm = get_llm()

        # Store in session
        st.session_state.vectorstore = vectorstore
        st.session_state.bm25 = bm25_ranker
        st.session_state.graph = graph
        st.session_state.llm = llm

        st.session_state.initialized = True

    st.success("✅ System Ready")


# =====================================================
# USER INPUT
# =====================================================

query = st.text_input(
    "🔎 Ask Clinical Question",
    placeholder="Example: Is a diabetic patient at risk if prescribed Metformin and Ibuprofen?"
)

# =====================================================
# PROCESS QUERY
# =====================================================

if query:

    st.divider()

    col1, col2 = st.columns([2, 1])

    # -------------------------------------------------
    # STEP 1️⃣: Extract Clinical Entities (NEW)
    # -------------------------------------------------

    entities = extract_entities(st.session_state.llm, query)

    disease = entities.get("disease")
    drug1 = entities.get("drug1")
    drug2 = entities.get("drug2")
    risk_factor = entities.get("risk_factor")

    st.subheader("🧬 Extracted Clinical Entities")
    st.json(entities)

    # -------------------------------------------------
    # LEFT SIDE → Retrieval + LLM
    # -------------------------------------------------

    with col1:

        st.subheader("🔍 Hybrid Retrieval Process")

        # Hybrid Search
        hybrid_results = hybrid_search(
            query,
            st.session_state.vectorstore,
            st.session_state.bm25,
            k=5
        )

        # -------------------------------------------------
        # STEP 2️⃣: Dynamic Knowledge Graph Risk Analysis
        # -------------------------------------------------

        risk_insights = analyze_risk(
            st.session_state.graph,
            disease=disease,
            drug1=drug1,
            drug2=drug2,
            risk_factor=risk_factor
        )

        # -------------------------------------------------
        # Build Context for LLM
        # -------------------------------------------------

        context = build_context(hybrid_results, risk_insights)

        prompt = f"""
        You are an advanced clinical risk intelligence system.

        Analyze the clinical risk using the structured context below.

        Provide:
        - Risk Level (Low / Medium / High)
        - Clinical Reasoning
        - Supporting Evidence

        Context:
        {context}
        """

        response = st.session_state.llm.invoke(prompt)

        # Display LLM Output
        st.subheader("🩺 Risk Analysis Result")
        st.markdown(response.content)

        # Show Retrieval Explainability
        with st.expander("📚 Hybrid Retrieval Evidence (Explainability)"):
            for idx, (doc, score) in enumerate(hybrid_results):
                st.markdown(f"### Chunk {idx+1}")
                st.write(f"Hybrid Score: {round(score, 4)}")
                st.write(doc.page_content)
                st.divider()

    # -------------------------------------------------
    # RIGHT SIDE → Knowledge Graph Visualization
    # -------------------------------------------------

    with col2:

        st.subheader("🌐 Knowledge Graph")

        # -------------------------------------------------
        # STEP 3️⃣: Build Relevant Subgraph (NEW)
        # -------------------------------------------------

        relevant_entities = [
            e for e in [disease, drug1, drug2, risk_factor]
            if e and e in st.session_state.graph
        ]

        if relevant_entities:
            subgraph = get_relevant_subgraph(
                st.session_state.graph,
                relevant_entities
            )
            visualize_graph(subgraph)
        else:
            st.info("No relevant entities found in Knowledge Graph.")

        st.subheader("🧠 Graph Risk Signals")

        if risk_insights:
            for insight in risk_insights:
                st.write(f"• {insight}")
        else:
            st.write("No structural risk detected.")

