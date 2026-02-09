from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_core.output_parsers import StrOutputParser

# Import our modules
from src.agents import CareerAgents
from src.tasks import CareerTasks
from src.utils import parse_json_safely

# 1. Define State
class AgentState(TypedDict):
    resume_text: str
    job_description: str
    jd_validation: dict
    validation_passed: bool
    analysis: dict
    latex_template: str
    optimized_content: str
    tailored_resume: str
    cover_letter: str
    error_message: str

# 2. Initialize Instances
agents = CareerAgents()
tasks = CareerTasks()

# 3. Define Nodes

def validator_node(state):
    """Validate if the job description is actually a JD"""
    print("🔍 Validating job description...")
    chain = tasks.validate_job_description() | agents.validator() | StrOutputParser()
    res = chain.invoke({"text": state["job_description"]})
    validation = parse_json_safely(res)
    
    is_valid = validation.get("is_valid", False)
    confidence = validation.get("confidence", 0)
    
    if is_valid:
        print(f"✓ Valid job description detected (confidence: {confidence}%)")
        return {
            "jd_validation": validation,
            "validation_passed": True,
            "error_message": ""
        }
    else:
        content_type = validation.get("content_type", "unknown")
        feedback = validation.get("feedback", "Invalid job description format")
        print(f"✗ Validation failed: {content_type}")
        print(f"  Feedback: {feedback}")
        return {
            "jd_validation": validation,
            "validation_passed": False,
            "error_message": feedback
        }

def strategist_node(state):
    print("✓ Analyzing job fit...")
    chain = tasks.analyze_job_fit() | agents.senior_strategist() | StrOutputParser()
    res = chain.invoke({"jd": state["job_description"], "resume": state["resume_text"]})
    analysis = parse_json_safely(res)
    print(f"  Match Score: {analysis.get('match_score', 'N/A')}")
    print(f"  Missing Keywords: {len(analysis.get('missing_keywords', []))} found")
    return {"analysis": analysis}

def architect_node(state):
    print("✓ Extracting LaTeX template structure...")
    chain = tasks.reverse_engineer_template() | agents.latex_architect() | StrOutputParser()
    res = chain.invoke({"resume": state["resume_text"]})
    return {"latex_template": res}

def writer_node(state):
    print("✓ Writing ATS-optimized content...")
    keywords = state["analysis"].get("missing_keywords", [])
    chain = tasks.write_optimized_content() | agents.content_writer() | StrOutputParser()
    
    res = chain.invoke({
        "jd": state["job_description"],
        "resume": state["resume_text"], 
        "keywords": keywords
    })
    return {"optimized_content": res}

def merger_node(state):
    print("✓ Compiling final tailored resume...")
    chain = tasks.compile_final_resume() | agents.latex_architect() | StrOutputParser()
    res = chain.invoke({
        "template": state["latex_template"], 
        "content": state["optimized_content"]
    })
    clean_res = res.replace("```latex", "").replace("```", "").strip()
    return {"tailored_resume": clean_res}

def cl_node(state):
    print("✓ Generating professional cover letter...")
    chain = tasks.write_student_cover_letter() | agents.student_ghostwriter() | StrOutputParser()
    res = chain.invoke({
        "jd": state["job_description"], 
        "resume": state["resume_text"]
    })
    clean_res = res.replace("```latex", "").replace("```", "").strip()
    return {"cover_letter": clean_res}

# 4. Conditional routing function
def should_continue(state):
    """Route based on validation result"""
    if state.get("validation_passed", False):
        return "proceed"
    else:
        return "stop"

# 5. Build the Graph
workflow = StateGraph(AgentState)

# Add Nodes
workflow.add_node("validator", validator_node)
workflow.add_node("strategist", strategist_node)
workflow.add_node("architect", architect_node)
workflow.add_node("writer", writer_node)
workflow.add_node("merger", merger_node)
workflow.add_node("cl_writer", cl_node)

# Set Flow with Conditional Logic
workflow.set_entry_point("validator")

# Conditional routing after validation
workflow.add_conditional_edges(
    "validator",
    should_continue,
    {
        "proceed": "strategist",
        "stop": END
    }
)

workflow.add_edge("strategist", "architect")
workflow.add_edge("strategist", "cl_writer")  # Parallel track
workflow.add_edge("architect", "writer")
workflow.add_edge("writer", "merger")
workflow.add_edge("merger", END)
workflow.add_edge("cl_writer", END)

app = workflow.compile()