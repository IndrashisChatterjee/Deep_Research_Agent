from src.states.state_scope import AgentState,AgentInputState
from src.agents.scoping_agents import ClarificationAgent, ResearchBriefAgent
from langgraph.graph import START, StateGraph, END

#Graph workflow definition for the scoping phase of the research agent
scoping_graph = StateGraph(AgentState, input_schema=AgentInputState)

# Add workflow nodes
scoping_graph.add_node("ClarificationAgent", ClarificationAgent)
scoping_graph.add_node("ResearchBriefAgent", ResearchBriefAgent)

# Add workflow edges
scoping_graph.add_edge(START, "ClarificationAgent")
scoping_graph.add_edge("ResearchBriefAgent", END)

#compile the graph to create an executable workflow
scoping_workflow = scoping_graph.compile()
