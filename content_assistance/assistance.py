from content_assistance.utils.nodes import generate_frame,generate_problem,initiate_all_interviews,human_feedback,generate_bolg
from content_assistance.utils.states import BlogState
from langgraph.graph import StateGraph,END

workflow = StateGraph(BlogState)

workflow.add_node("generate_frame", generate_frame)
workflow.add_node("generate_problem", generate_problem)
workflow.add_node("human_feedback",human_feedback)
workflow.add_node("generate_bolg", generate_bolg)
# Define execution order
workflow.set_entry_point("generate_problem")  
workflow.add_edge("generate_problem","generate_frame")
workflow.add_edge("generate_frame","human_feedback")

workflow.add_conditional_edges("human_feedback", initiate_all_interviews, ["generate_frame", "generate_bolg"])
workflow.add_edge("generate_bolg",END)

# Compile the graph
app = workflow.compile(interrupt_before=["human_feedback"])

