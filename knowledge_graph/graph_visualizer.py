from pyvis.network import Network
import streamlit as st
import streamlit.components.v1 as components
import tempfile
import os

def visualize_graph(graph):
    """
    Convert NetworkX graph to interactive PyVis graph
    and render inside Streamlit.
    """

    net = Network(height="500px", width="100%", directed=True)

    # Add nodes
    for node, data in graph.nodes(data=True):
        node_type = data.get("type", "default")

        color = "#6c5ce7"  # default purple

        if node_type == "Disease":
            color = "#e17055"
        elif node_type == "Drug":
            color = "#0984e3"
        elif node_type == "Condition":
            color = "#00b894"

        net.add_node(node, label=node, color=color)

    # Add edges
    for source, target, data in graph.edges(data=True):
        relation = data.get("relation", "")
        net.add_edge(source, target, label=relation)

    # Save to temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".html") as tmp_file:
        net.save_graph(tmp_file.name)
        tmp_file_path = tmp_file.name

    # Read and render inside Streamlit
    with open(tmp_file_path, "r", encoding="utf-8") as f:
        html = f.read()

    components.html(html, height=550)

    os.unlink(tmp_file_path)
