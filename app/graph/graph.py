from langgraph.graph import StateGraph
from langgraph.graph import START, END

from app.graph.state import WorkflowState
from app.graph.ingestion_nodes import (
    load_document_node,
    chunk_sections_node,
    embedding_node,
    qdrant_store_node
)
from app.graph.section_nodes import (
    constitution_llm,
    specification_llm,
    section_llm
)


builder = StateGraph(WorkflowState)

# -----------------------------------
# Add Nodes
# -----------------------------------
builder.add_node("load_document", load_document_node)
builder.add_node("chunk_sections", chunk_sections_node)
builder.add_node("generate_embeddings", embedding_node)
builder.add_node("store_qdrant", qdrant_store_node)
builder.add_node("rewrite_constitution", constitution_llm)
builder.add_node("specification_llm", specification_llm)
builder.add_node("section_llm", section_llm)


# # -----------------------------------
# # Sequential Edges
# # -----------------------------------
# builder.add_edge(START, "load_document")
# builder.add_edge("load_document", "chunk_sections")
# builder.add_edge("chunk_sections", "generate_embeddings")
# builder.add_edge("generate_embeddings", "store_qdrant")
# builder.add_edge("store_qdrant", "constitution_llm")
# builder.add_edge("constitution_llm", "specification_llm")
# builder.add_edge("specification_llm", "section_llm")
# builder.add_edge("section_llm", END)


# -------------------------
# Edges
# -------------------------
builder.add_edge(START, "load_document")

# Parallel starts here
builder.add_edge("load_document", "chunk_sections")
builder.add_edge("load_document", "rewrite_constitution")

# Branch 1
builder.add_edge("chunk_sections", "generate_embeddings")
builder.add_edge("generate_embeddings", "store_qdrant")
builder.add_edge("store_qdrant", END)

# Branch 2
builder.add_edge("rewrite_constitution", "specification_llm")
builder.add_edge("specification_llm", "section_llm")
builder.add_edge("section_llm", END)


graph = builder.compile()


# -----------------------------------
# Save Mermaid Workflow Diagram
# -----------------------------------
mermaid_code = graph.get_graph().draw_mermaid()

with open("workflow_graph.mmd", "w", encoding="utf-8") as f:
    f.write(mermaid_code)

print("Mermaid file saved as workflow_graph.mmd")


# Optional: Save PNG image
try:
    png_data = graph.get_graph().draw_mermaid_png()

    with open("workflow_graph.png", "wb") as f:
        f.write(png_data)

    print("Workflow image saved as workflow_graph.png")

except Exception as e:
    print(f"PNG image not saved: {e}")


# -----------------------------------
# Read Global Constitution
# -----------------------------------
file_path = "data/constitutions/Profile Constitution.md"

with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()

print("Read Constitution Text")


# -----------------------------------
# Trigger Workflow
# -----------------------------------
inp_state = {
    "file_path": r"data\company_docs\bharat_tech_solutions_company_profile 2.pdf",

    "company_id": "123",

    "raw_text": "",

    "sections": {},

    "chunked_chunks": [],

    "embedded_chunks": [],

    "vector_store_status": "",

    "global_constitution": content,

    "constitution": "",

    "specification": "",

    "final_output": "",

    "current_step": "",

    "status": "",

    "error": ""
}

result = graph.invoke(inp_state)


# -----------------------------------
# Print Results
# -----------------------------------
print("Workflow Status:", result.get("status"))
print("Current Step:", result.get("current_step"))
print("Error:", result.get("error"))

print("\nFinal Output:")
print(result.get("final_output"))