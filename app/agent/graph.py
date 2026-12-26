import json
from app.agent.scoring import validate_scores, aggregate_scores
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from app.agent.state import InterviewState
from app.agent.prompts import CTO_INTERVIEWER_PROMPT, EVALUATOR_PROMPT
from app.config import settings

# 1. Initialize the Updated Production LLMs
chat_llm = ChatGroq(api_key=settings.GROQ_API_KEY, model=settings.GROQ_CHAT_MODEL, temperature=0.7)
eval_llm = ChatGroq(api_key=settings.GROQ_API_KEY, model=settings.GROQ_EVAL_MODEL, temperature=0).bind(response_format={"type": "json_object"})

def evaluator_node(state: InterviewState):
    """Silently grades the candidate's last answer and captures a detailed critique."""
    chat_history = state.get("chat_history", [])
    
    if not chat_history or chat_history[-1]["role"] == "interviewer":
        # Older StateGraph releases require a node to write at least one state field.
        return {"chat_history": chat_history}

    candidate_answer = chat_history[-1]["content"]
    prompt = EVALUATOR_PROMPT
    
    try:
        response = eval_llm.invoke([
            SystemMessage(content=prompt),
            HumanMessage(content=json.dumps({"question": chat_history[-2]["content"] if len(chat_history) >= 2 else "", "answer": candidate_answer}))
        ])
        
        score_data = json.loads(response.content)
        scores = validate_scores(score_data)
        critique = score_data["critique"]
        if not isinstance(critique, str) or not critique.strip():
            raise ValueError("Invalid evaluation critique")
        evaluations = state.get("evaluations", []) + [scores]
        critiques = state.get("critiques", []) + [critique]
        return {"metrics": aggregate_scores(evaluations), "evaluations": evaluations, "critiques": critiques, "feedback_summary": "\n".join(critiques)}
    except Exception:
        raise RuntimeError("Candidate evaluation unavailable") from None

def interviewer_node(state: InterviewState):
    """Acts as the CTO and generates the next interview question."""
    current_idx = state.get("current_question_index", 1)
    total_q = state.get("total_questions", 3)
    
    # Check if the interview limit has been reached before generating a question
    if current_idx > total_q:
        return {"interview_complete": True}

    # Prepare the prompt with the current state context
    prompt = CTO_INTERVIEWER_PROMPT.format(
        current_topic=state.get("current_topic", "General Architecture"),
        question_index=current_idx,
        total_questions=total_q
    )
    
    # Build the message history for LangChain
    messages = [SystemMessage(content=prompt)]
    for msg in state.get("chat_history", []):
        if msg["role"] == "interviewer":
            messages.append(AIMessage(content=msg["content"]))
        else:
            messages.append(HumanMessage(content=msg["content"]))

    # Generate the next question
    response = chat_llm.invoke(messages)
    
    # Append the new question to the chat history
    new_history = state.get("chat_history", []) + [{"role": "interviewer", "content": response.content}]
    
    return {
        "chat_history": new_history,
        "current_question_index": current_idx + 1
    }

# 2. Define the Conditional Routing Logic
def route_interview_flow(state: InterviewState):
    """Determines whether to transition to END or continue looping back to evaluation."""
    if state.get("interview_complete") or state.get("current_question_index", 1) > state.get("total_questions", 3):
        return "end_session"
    return "continue_session"

# 3. Build the Modern LangGraph State Machine
workflow = StateGraph(InterviewState)

# Register our operational nodes
workflow.add_node("evaluator", evaluator_node)
workflow.add_node("interviewer", interviewer_node)

# START goes straight to evaluator to parse input state
workflow.add_edge(START, "evaluator")
# Evaluator always passes logical control sequentially to interviewer
workflow.add_edge("evaluator", "interviewer")

# One graph invocation per candidate turn; do not generate the entire interview at once.
workflow.add_edge("interviewer", END)

# Compile the graph into an executable agent
agent_executor = workflow.compile()