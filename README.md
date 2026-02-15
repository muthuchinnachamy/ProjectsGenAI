# 🏥 Healthcare Clinical Risk Intelligence Engine

Hybrid RAG + BM25 + Knowledge Graph + Low-Cost LLM\
Built using Streamlit + LangChain

------------------------------------------------------------------------

## 🚀 Project Overview

The **Healthcare Clinical Risk Intelligence Engine** is a hybrid AI
system that combines:

-   🔎 Semantic Retrieval (FAISS)
-   📚 Lexical Re-ranking (BM25)
-   🌐 Knowledge Graph Multi-hop Reasoning
-   🤖 Low-cost LLM (gpt-4o-mini)
-   🎨 Interactive Graph Visualization (PyVis)

The system reduces hallucination and improves explainability by
combining unstructured document retrieval with structured clinical
knowledge reasoning.

------------------------------------------------------------------------

## 🎯 Problem Statement

Traditional RAG systems: - Retrieve text - Lack structured reasoning -
May hallucinate - Cannot perform multi-hop clinical inference

This system solves that by integrating:

1.  Hybrid retrieval (vector + BM25)
2.  Structured knowledge graph traversal
3.  Dynamic entity extraction from user queries

------------------------------------------------------------------------

## 🧠 System Architecture

User Query\
↓\
Entity Extraction (LLM + Rule Normalization)\
↓\
Hybrid Retrieval (FAISS + BM25)\
↓\
Knowledge Graph Reasoning\
↓\
Context Aggregation\
↓\
Low-Cost LLM (gpt-4o-mini)\
↓\
Risk Analysis + Explanation + Graph Visualization

------------------------------------------------------------------------

## 🏗 Project Structure

healthcareclinicalriskai/ │ ├── app.py ├── config.py ├──
requirements.txt │ ├── data/ │ ├── clinical_guidelines.txt │ ├──
drug_interactions.txt │ └── patient_cases.txt │ ├── rag/ │ ├──
document_loader.py │ ├── chunking.py │ ├── vector_store.py │ ├──
bm25_ranker.py │ └── hybrid_retriever.py │ ├── knowledge_graph/ │ ├──
kg_builder.py │ ├── kg_query.py │ └── graph_visualizer.py │ ├── llm/ │
└── llm_engine.py │ ├── utils/ │ ├── context_builder.py │ └──
entity_extractor.py │ └── .env

------------------------------------------------------------------------

## 🔬 Core Features

✅ Hybrid Retrieval (FAISS + BM25)\
✅ Knowledge Graph Multi-hop Reasoning\
✅ Entity Extraction & Normalization\
✅ Explainable Evidence View\
✅ Interactive Graph Visualization\
✅ Low-Cost AI Model Usage

------------------------------------------------------------------------

## 💰 AI Models Used

-   Embeddings: text-embedding-3-small\
-   LLM: gpt-4o-mini

Optimized for low cost and high reasoning quality.

------------------------------------------------------------------------

## 🛠 Installation

1️⃣ Clone Repository\
git clone `<repo-url>`{=html}\
cd healthcareclinicalriskai

2️⃣ Create Virtual Environment\
python -m venv venv\
source venv/bin/activate (Mac/Linux)\
venv`\Scripts`{=tex}`\activate      `{=tex}(Windows)

3️⃣ Install Dependencies\
pip install -r requirements.txt

4️⃣ Add API Key\
Create .env file:

OPENAI_API_KEY=your_api_key_here

5️⃣ Run Application\
streamlit run app.py

------------------------------------------------------------------------

## 🧪 Example Queries

Is a 65-year-old diabetic patient at risk?\
Is Metformin safe with Ibuprofen?\
What to suggest for a diabetic patient?

------------------------------------------------------------------------

## 🏆 Why This Is Buildathon-Ready

-   Modular architecture
-   Hybrid AI design
-   Multi-hop graph reasoning
-   Explainability-first
-   Scalable to Neo4j production graph
-   Cost-efficient model usage

------------------------------------------------------------------------

## 👨‍💻 Built For

Buildathon / Conference Demo\
GenAI Architect Implementation
