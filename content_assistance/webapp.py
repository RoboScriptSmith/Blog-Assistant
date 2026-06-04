
import streamlit as st
from utils.nodes import generate_frame,generate_problem,generate_bolg
from utils.states import BlogState
from langgraph.graph import StateGraph,END
from langgraph.checkpoint.memory import MemorySaver

memory = MemorySaver()
st.set_page_config(layout="wide")
st.title ("AmpleWork Blogger :robot_face: : Your AI Blogs writer")
with st.sidebar:
    st.title("Input Your Blog Details")
    st.subheader("Enter details of your blog you want to generate")
    blog_title = st.text_input("Title")
    primary_keyword = st.text_area("Primary Keywords(comma-seperated)")
    submit_button = st.button("Generate Blog")
if submit_button:
    
    workflow = StateGraph(BlogState)

    workflow.add_node("generate_frame", generate_frame)
    workflow.add_node("generate_problem", generate_problem)
    workflow.add_node("generate_bolg", generate_bolg)

    # Define execution order
    workflow.set_entry_point("generate_problem")  
    workflow.add_edge("generate_problem","generate_frame")
    workflow.add_edge("generate_problem","generate_frame")
    workflow.add_edge("generate_frame", "generate_bolg")
    workflow.add_edge("generate_bolg", END)
   

    # Compile the graph
    app = workflow.compile(checkpointer=memory)
    config = {"configurable": {"thread_id": "2"}}
    input_data = {"topic": blog_title,
                  "keywords":primary_keyword}
    result = app.invoke(input_data,config=config)

    st.write(result["frame"])
    st.write(result["blog_info"])
