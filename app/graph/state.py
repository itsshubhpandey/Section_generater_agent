from typing import TypedDict, Optional, List, Dict, Any


class WorkflowState(TypedDict):
    # Input fields
    file_path: str
    company_id: str

    # Processing state
    raw_text: str
    sections: Dict[str, Any]
    chunked_chunks: List[str]
    embedded_chunks: List[List[float]]
    vector_store_status: str

    global_constitution : Optional[str]

    # Output fields
    constitution: Optional[str]
    specification: Optional[str]
    final_output: Optional[str]

    # Metadata
    current_step: Optional[str]
    status: Optional[str]
    error: Optional[str]