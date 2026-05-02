from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from .state import GraphState, InteractionStateDict
from .tools import hcp_tools
from langgraph.prebuilt import ToolNode
from core.config import settings

llm = ChatGroq(
    model="llama-3.3-70b-versatile", 
    temperature=0, 
    api_key=settings.GROQ_API_KEY
)
llm_with_tools = llm.bind_tools(hcp_tools)

def chat_node(state: GraphState):
    messages = state["messages"]
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}

# Create the graph
workflow = StateGraph(GraphState)

# Add nodes
workflow.add_node("agent", chat_node)
workflow.add_node("tools", ToolNode(hcp_tools))

# Add edges
workflow.set_entry_point("agent")

# We define a conditional edge from the agent
def should_continue(state: GraphState):
    messages = state["messages"]
    last_message = messages[-1]
    if last_message.tool_calls:
        return "tools"
    return END

workflow.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
workflow.add_edge("tools", "agent")

# Compile graph
app = workflow.compile()
