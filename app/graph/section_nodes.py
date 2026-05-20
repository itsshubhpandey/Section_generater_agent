from langchain_mistralai import ChatMistralAI
from langchain_groq import ChatGroq
from app.graph.state import WorkflowState
from app.prompts.constitution_prompt import CONSTITUTION_PROMPT
from app.prompts.specification_prompt import SPECIFICATION_PROMPT
from app.prompts.section_prompt import SECTION_EXTRACTION_PROMPT
from dotenv import load_dotenv


load_dotenv()


# =====================================================
# Load LLM
# ======================================================
llm = ChatMistralAI(
    model="mistral-large-latest",
    temperature=0.4,
)

# llm = ChatGroq(
#     model="llama-3.1-70b-versatile",
#     temperature=0.4,
# )


def constitution_llm(state: WorkflowState):
    try:
        print("Running Constitution Node")

        formatted_messages = CONSTITUTION_PROMPT.invoke({
            "global_constitution": state["global_constitution"],
            "company_text": state["raw_text"]
        })

        response = llm.invoke(formatted_messages)

        print("Constitution Generated Successfully")

        return {
            "constitution": response.content,
            "current_step": "constitution_completed",
            "status": "running",
            "error": None
        }

    except Exception as e:
        print("Constitution Node Error:", e)
        raise e
    


def specification_llm(state: WorkflowState):

    try:
        print("Running Specification Node")

        if not state.get("constitution"):
            raise ValueError("Constitution is missing")

        formatted_messages = SPECIFICATION_PROMPT.invoke(
            {
                "constitution": state["constitution"],
                "company_text": state["raw_text"]
            }
        )

        response = llm.invoke(formatted_messages)

        print("Specification Generated Successfully")

        return {
            "specification": response.content,
            "current_step": "specification_completed",
            "status": "running",
            "error": None
        }

    except Exception as e:

        return {
            "status": "failed",
            "error": f"Specification Node Error: {str(e)}"
        }


def section_llm(state: WorkflowState):

    try:
        print("Running Section Generator Node")

        if not state.get("constitution"):
            raise ValueError("Constitution is missing")

        if not state.get("specification"):
            raise ValueError("Specification is missing")

        formatted_messages = SECTION_EXTRACTION_PROMPT.invoke(
            {
                "constitution": state["constitution"],
                "specification": state["specification"],
                "company_text": state["raw_text"]
            }
        )

        response = llm.invoke(formatted_messages)

        print("Section Extracted Successfully")

        return {
            "final_output": response.content,
            "current_step": "section_extraction_completed",
            "status": "completed",
            "error": None
        }

    except Exception as e:

        return {
            "status": "failed",
            "error": f"Section Node Error: {str(e)}"
        }