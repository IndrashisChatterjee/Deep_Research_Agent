# Agents for the Scoping Phase of the Research Workflow
"""User Clarification and Research Brief Generation.

This module implements the scoping phase of the research workflow, where we:
1. Assess if the user's request needs clarification
2. Generate a detailed research brief from the conversation

The workflow uses structured output to make deterministic decisions about
whether sufficient context exists to proceed with research.
"""
from notebooks.utils import get_today_str
from typing_extensions import Literal
from langchain_core.messages import AIMessage, HumanMessage, get_buffer_string
from langgraph.types import Command
from src.prompts import clarify_with_user_instructions, transform_messages_into_research_topic_prompt
from src.schemas.schemas_scope import ClarifyWithUserSchema, ResearchBriefSchema
from src.states.state_scope import AgentInputState, AgentState
from langgraph.graph import END
from src.llm_client import get_ollama

model=get_ollama()



def ClarificationAgent(state: AgentState) -> Command[Literal["ResearchBriefAgent", "__end__"]]:
    """ Determine if the user's request contains sufficient information to proceed with research.

    Uses structured output to make deterministic decisions and avoid hallucination.
    Routes to either research brief generation or ends with a clarification question."""

    # Set up structured output model

    structured_output_model = model.with_structured_output(ClarifyWithUserSchema)
    # Generate structured output based on user messages 
    response = structured_output_model.invoke([
        HumanMessage(content=clarify_with_user_instructions.format(
            messages=get_buffer_string(messages=state["messages"]),
            date=get_today_str()
        ))
        ])


    if response.need_clarification:
        # If clarification is needed, end the workflow and ask user for more info
        return Command(
            goto=END,
            update={"messages":[AIMessage(content=response.clarification_questions)]}
        )
    else:
        # If no clarification is needed, save the research brief and proceed to research phase
        return Command(
            goto="ResearchBriefAgent",
            update={"messages":[AIMessage(content=response.verification)]}
        )



def ResearchBriefAgent(state: AgentState):
    """Transform the conversation history into a comprehensive research brief.

    Uses structured output to ensure the brief follows the required format
    and contains all necessary details for effective research."""
    # Set up structured output model
    structured_output_model = model.with_structured_output(ResearchBriefSchema)

    # Generate research brief from conversation history
    response = structured_output_model.invoke([
        HumanMessage(content=transform_messages_into_research_topic_prompt.format(
            messages=get_buffer_string(messages=state.get("messages", [])),
            date=get_today_str()

        ))
        ])
     # Update state with generated research brief and pass it to the supervisor
    return {
        "research_brief":response.research_brief,
        "supervisor_messages":[HumanMessage(content=f"{response.research_brief}.")]}
